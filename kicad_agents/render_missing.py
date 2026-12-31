r"""Discover catalogue recipes and launch an isolated, resumable render queue.

Run action_render_missing.bat for a fresh scan and automatic rendering.
Use Python 3.12 (py -3.12), Blender and KiCad's 3D models. Set OOMP_BLENDER
or OOMP_KICAD_3DMODEL_DIR for custom installs. The first run installs Python
dependencies in C:\oomp_render\env. Workers probe for GPU support at startup.

Each C:\oomp_render\run-* contains discovery.json, review.json and queue.json. Workers
write results.jsonl, per-part logs and any replaced renders under previous/.
Only validated studio, mat and supported pinout files go to queue/gpu_renders. Published
parts are left alone. Rerun the launcher to retry failures and find new work.
"""
import argparse
from collections import Counter
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import traceback

from kicad_agents import pinout_render_action as pinout
from kicad_agents.intake_render import _REVIEWED_LED_RENDERERS, blender_path
from kicad_agents.render_environment import ensure_environment
from kicad_agents.mat_render_action import matches_text_hash
from kicad_agents.specialized_render_dispatch import ARTIFACTS, REGISTRY, digest, required_adapter

ROOT = Path(__file__).resolve().parents[1]
WORK = Path("C:/oomp_render")
RECIPES = Path("source_file/display_render/recipes.json")
OUTPUT = Path("queue/gpu_renders")
DISPLAY = Path("data/display_render")
RADIAL = "radial_aluminum_capacitor"


def read(path):
    return json.loads(path.read_bytes())


def added_parts(root):
    """Use exact catalogue IDs, including reused orders and split ranks."""
    ids = {p.parent.name for p in (root / "config/zcode_part_details").glob("*/working.yaml")}
    for path in (root / "queue").glob("*/progress.csv"):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                if row.get("status") == "scene prepared":
                    ids.update(item.strip() for item in row["catalogue_id"].split("|"))
    return {key for key in ids if re.fullmatch("electronic_[a-z0-9_]+", key)}


def complete(folder, key, recipe, *, pair_only=False):
    """Check portable outputs without requiring the original machine's renderer."""
    try:
        studio = read(folder / "manifest.json")
        mat = read(folder / "mat_manifest.json")
        return (studio["part_id"] == mat["part_id"] == key
                and studio["purpose"] == "display_only" and studio["recipe"] == recipe
                and studio["recipe_sha256"] == hashlib.sha256(json.dumps(recipe, sort_keys=True).encode()).hexdigest()
                and matches_text_hash(folder / "manifest.json", mat["inputs"]["manifest.json"])
                and all(digest(folder / name) == studio["artifacts"][name]["sha256"]
                        for name in ("render.png", "preview.webp"))
                and all(digest(folder / name) == mat["artifacts"][name]
                        for name in ("mat.png", "mat_preview.webp"))
                and (pair_only or pinout.complete(folder, recipe)))
    except (OSError, KeyError, TypeError, ValueError):
        return False


def needs_pinout(folder, key, recipe):
    """Only backfill complete, reviewed pairs with a supported projection."""
    if not recipe.get("package") or not (folder / "mat_manifest.json").is_file():
        return False
    try:
        if pinout.current(folder):
            return False
        plan = pinout.sheet.layout(pinout.source_part(folder), read(folder / "manifest.json"))
        pinout.sheet.print_sheet(plan, None)
        return complete(folder, key, recipe, pair_only=True)
    except (OSError, ValueError, KeyError, IndexError, TypeError):
        return False


def published_job(folder, key, recipe):
    """Repair reviewed views in the queue while protecting the published originals."""
    if not recipe.get("package"):
        return None
    if not complete(folder, key, recipe, pair_only=True):
        return "refresh"
    if not pinout.complete(folder, recipe):
        return "pinout"
    return None


def discover(root, recipes):
    groups = {"pending": [], "refresh": [], "pinout": [], "complete": [], "published": [], "no_recipe": []}
    added = added_parts(root)
    candidates = sorted(added | recipes.keys())
    for number, key in enumerate(candidates, 1):
        if number % 250 == 0:
            print(f"Scanning part {number} of {len(candidates)}", flush=True)
        output = root / OUTPUT / key / DISPLAY
        published = root / "parts" / key / DISPLAY
        if (published / "render.png").is_file():
            status = "published"
            job = published_job(published, key, recipes[key]) if key in recipes else None
            if job:
                status = "complete" if complete(output, key, recipes[key]) else job
        elif key not in added and not (root / "parts_source" / key / "working.yaml").is_file():
            continue
        elif key not in recipes:
            status = "no_recipe"
        elif not output.exists():
            status = "pending"
        elif complete(output, key, recipes[key]):
            status = "complete"
        elif needs_pinout(output, key, recipes[key]):
            status = "pinout"
        else:
            status = "refresh"
        groups[status].append(key)
    return groups


def studio_args(key, recipe, output):
    model = recipe["model"]
    required = required_adapter(recipe)
    if required:
        module, expected = required
        if module not in REGISTRY or digest(ROOT / "kicad_agents" / (module + ".py")) != expected:
            raise ValueError("Unregistered or changed specialist adapter")
        return [module, *REGISTRY[module](key, output)]
    if key in _REVIEWED_LED_RENDERERS:
        return [_REVIEWED_LED_RENDERERS[key], "--output", str(output)]
    if model["relative_path"].endswith(".py"):
        raise ValueError("Drawing has no registered renderer")
    module = "display_render_radial" if recipe["family"] == RADIAL else "display_render"
    return [module, key, "--output", str(output)]


def filter_jobs(groups, recipes):
    """Separate catalogue records that need source or adapter review before rendering."""
    review = {}
    for status in ("pending", "refresh", "pinout"):
        for key in groups[status]:
            recipe = recipes[key]
            try:
                if status != "pinout":
                    studio_args(key, recipe, OUTPUT / key / DISPLAY)
                evidence = recipe.get("marking", {}).get("evidence")
                if evidence and digest(ROOT / evidence["file"]) != evidence["sha256"]:
                    raise ValueError(f"Source hash mismatch for {evidence['file']}")
            except (KeyError, OSError, TypeError, ValueError) as exc:
                review[key] = str(exc)
        groups[status] = [key for key in groups[status] if key not in review]
    groups["review"] = sorted(review)
    return review


def check_inputs(key, recipe, recipes=None):
    from kicad_agents.display_render import locate_model
    model = recipe["model"]
    relative = model["relative_path"]
    model_root = None
    if relative.startswith("kicad_agents/"):
        path = ROOT / relative
    else:
        # A newer KiCad installation may have replaced a reviewed STEP file.
        archive = ROOT / "source_file/display_render/kicad-10.0.5"
        candidate = (archive / relative).resolve()
        if candidate.is_relative_to(archive.resolve()) and candidate.is_file() and digest(candidate) == model["sha256"]:
            model_root = archive
            path = candidate
        else:
            path = locate_model(relative)
    evidence = recipe["marking"]["evidence"]
    for file, expected in [(path, model["sha256"]), (ROOT / evidence["file"], evidence["sha256"])]:
        if digest(file) != expected:
            raise ValueError(f"Source hash mismatch for {file}")
    if key in _REVIEWED_LED_RENDERERS:
        from importlib import import_module
        name = _REVIEWED_LED_RENDERERS[key]
        if "studio_bridge_sha256" not in model or (ROOT / "kicad_agents" / (name + "_queue.py")).is_file():
            adapter = import_module("kicad_agents." + name + "_queue")
            expected = adapter.prepare(recipes if recipes is not None else {key: recipe})
        else:
            # Standalone drawing adapters expose their own reviewed recipe.
            adapter = import_module("kicad_agents." + name)
            expected = adapter.recipe()
        if adapter.PART != key or expected != recipe:
            raise ValueError("Registered drawing differs from recipe")
    return model_root


def same_volume(folder, parent):
    return folder.stat().st_dev == parent.stat().st_dev


def install(folder, destination, backup):
    """Move only verified outputs. Keep prior generated files outside Git."""
    allowed = set(ARTIFACTS + pinout.ARTIFACTS)
    names = {p.name for p in folder.iterdir()}
    if (names not in (set(ARTIFACTS), allowed)
            or any(not p.is_file() or p.is_symlink() for p in folder.iterdir())):
        raise ValueError("Unexpected staging contents")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_symlink() or destination.is_junction():
        raise ValueError("Refusing to replace a linked output directory")
    if destination.exists():
        if any(p.name not in allowed or not p.is_file() or p.is_symlink() for p in destination.iterdir()):
            raise ValueError("Output contains other files, preserving it")
    if not same_volume(folder, destination.parent):
        # A checkout on another volume needs a local copy for the final rename.
        # Only finished artifacts cross drives. Keep the backup on C:.
        with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
            local = Path(temp) / "finished"
            shutil.copytree(folder, local)
            if any(digest(local / name) != digest(folder / name) for name in names):
                raise ValueError("Output changed during copy")
            if destination.exists():
                shutil.copytree(destination, backup)
            swap(local, destination, Path(temp) / "previous")
    else:
        swap(folder, destination, backup)


def swap(folder, destination, backup):
    if destination.exists():
        backup.parent.mkdir(parents=True, exist_ok=True)
        destination.rename(backup)
    try:
        folder.rename(destination)
    except BaseException:
        if backup.exists():
            backup.rename(destination)
        raise


def process(run, key, recipe, preflight, log, recipes=None):
    destination = ROOT / OUTPUT / key / DISPLAY
    published = ROOT / "parts" / key / DISPLAY
    if complete(destination, key, recipe):
        return "skipped"
    source = published if (published / "render.png").is_file() else destination
    if source == published:
        job = published_job(source, key, recipe)
        if job is None:
            return "skipped"
        backfill = job == "pinout"
    else:
        backfill = needs_pinout(source, key, recipe)
    model_root = check_inputs(key, recipe, recipes)
    with tempfile.TemporaryDirectory(dir=run) as temp:
        folder = Path(temp) / key / DISPLAY
        if backfill:
            phases = [("render_missing_mat", [str(folder), "--pinout-only"])]
        else:
            module, *args = studio_args(key, recipe, folder)
            phases = [(module, args), ("render_missing_mat", [str(folder)])]
        if preflight:
            return "ready"
        folder.mkdir(parents=True)
        if backfill:
            print("  Reusing studio and mat for pinout", flush=True)
            for name in ARTIFACTS:
                shutil.copy2(source / name, folder / name)
        env = dict(os.environ, OOMP_DETAILED_RENDER_PYTHON=sys.executable, OOMP_RENDER_BACKEND="auto_cuda")
        if model_root:
            env["OOMP_KICAD_3DMODEL_DIR"] = str(model_root.resolve())
        for phase, arguments in phases:
            # Some historical studio adapters accept only auto/scalar.
            if phase != "render_missing_mat" and (recipe["family"] == RADIAL or
                    phase in ("display_render_esp12s", "display_render_esp32_wroom", "display_render_to3_metal")):
                env["OOMP_RENDER_BACKEND"] = "auto"
            else:
                env["OOMP_RENDER_BACKEND"] = "auto_cuda"
            print(f"  {phase}", flush=True)
            subprocess.run([sys.executable, "-B", "-u", "-X", "utf8", "-m", "kicad_agents." + phase,
                            *arguments], cwd=run, env=env, check=True, stdout=log, stderr=subprocess.STDOUT)
        if not complete(folder, key, recipe) or read(ROOT / RECIPES).get(key) != recipe:
            raise ValueError("Output is incomplete or the recipe changed during rendering")
        if backfill and any(digest(source / name) != digest(folder / name) for name in ARTIFACTS):
            raise ValueError("Studio or mat changed during pinout rendering")
        if (source != published and (published / "render.png").exists()) or complete(destination, key, recipe):
            return "skipped"
        install(folder, destination, run / "previous" / key)
        return "rendered"


def worker(run, preflight):
    queue = read(run / "queue.json")
    recipes = read(ROOT / RECIPES)
    if queue:
        print("Blender:", blender_path())
    counts = Counter()
    with (run / "results.jsonl").open("a", encoding="utf8") as results:
        for number, key in enumerate(queue, 1):
            if not re.fullmatch("electronic_[a-z0-9_]+", key):
                raise ValueError("Invalid catalogue ID")
            print(f"[{number}/{len(queue)}] {key}", flush=True)
            result = {"id": key}
            with (run / (key + ".log")).open("a", encoding="utf8") as log:
                try:
                    result["status"] = process(run, key, recipes[key], preflight, log, recipes)
                except Exception as exc:
                    traceback.print_exc(file=log)
                    result.update(status="failed", error=str(exc))
                    print(f"  Failed: {exc}  See {log.name}")
            counts[result["status"]] += 1
            print(json.dumps(result), file=results, flush=True)
    print(dict(counts), run, flush=True)
    return int(bool(counts["failed"]))


def environment():
    return ensure_environment(WORK / "env", ROOT / "requirements-intake-render.txt")


def launch(args):
    WORK.mkdir(parents=True, exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="run-", dir=WORK))
    print(f"Discovering parts for {run}", flush=True)
    recipes = read(ROOT / RECIPES)
    groups = discover(ROOT, recipes)
    review = filter_jobs(groups, recipes)
    queue = (groups["pending"] + groups["refresh"] + groups["pinout"])[:args.limit]
    for name, data in [("discovery", groups), ("review", review), ("queue", queue)]:
        (run / (name + ".json")).write_text(json.dumps(data, indent=2), encoding="utf8")
    print({name: len(ids) for name, ids in groups.items()}, flush=True)
    print(f"Selected {len(queue)} parts. Queue: {run / 'queue.json'}", flush=True)
    if args.dry_run or not queue:
        return 0
    python = environment()
    batch = run / "run_queue.bat"
    mode = " --preflight" if args.preflight else ""
    batch.write_text(
        '@echo off\nsetlocal\ncd /d "%~dp0"\n'
        'set "PYTHONDONTWRITEBYTECODE=1"\n'
        'set "TEMP=%CD%"\nset "TMP=%CD%"\n'
        f'set "PYTHONPATH={ROOT}"\n'
        f'"{python}" -B -u -X utf8 -m kicad_agents.render_missing --worker "%CD%"{mode}\n'
        'exit /b %errorlevel%\n', encoding="utf8")
    print(f"Starting {batch}", flush=True)
    return subprocess.call([os.environ["COMSPEC"], "/d", "/c", batch.name], cwd=run)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--dry-run", action="store_true", help="Write only the external discovery report and queue")
    modes.add_argument("--preflight", action="store_true", help="Launch the worker and check sources without rendering")
    parser.add_argument("--limit", type=int, help="Select up to N missing parts")
    parser.add_argument("--worker", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if args.worker:
        from kicad_agents.render_device import report_devices
        os.environ["OOMP_RENDER_BACKEND"] = "auto_cuda"
        report_devices(blender_path())
        return worker(args.worker, args.preflight)
    # Pinout eligibility needs the same fonts, YAML and Pillow as rendering.
    # A clean PC may have these only in the queue's isolated Python.
    try:
        import PIL
        import yaml
    except ImportError:
        python = WORK / "env/Scripts/python.exe" if args.dry_run else environment()
        if not python.is_file() or python.resolve() == Path(sys.executable).resolve():
            raise SystemExit("Run --preflight once to install the render dependencies for discovery.")
        return subprocess.call([str(python), "-B", "-u", "-X", "utf8", "-m",
                                "kicad_agents.render_missing", *sys.argv[1:]], cwd=ROOT)
    return launch(args)


if __name__ == "__main__":
    raise SystemExit(main())
