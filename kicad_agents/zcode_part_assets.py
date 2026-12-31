"""Publish the source PDF and existing KiCad models for one YAML-defined part."""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from urllib.request import urlopen

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kicad_agents import kicad_sexpr as sx
from kicad_agents.display_render import locate_model
from kicad_agents.kicad_library_agent import Masters, build_part, retire_obsolete, write_changed, write_report
from zcode_part_details import KICAD_STEP_URL, SOURCE, read_definition


def collect_models(footprint_id, masters, data, report):
    footprint = masters.footprint_path(footprint_id)
    if footprint is None:
        report["issues"].append(f"Footprint unavailable: {footprint_id}")
        return
    nodes = sx.children(sx.parse(footprint.read_text(encoding="utf-8")), "model")
    if not nodes:
        report["issues"].append(f"No 3D model reference in {footprint_id}")
    for node in nodes:
        reference = str(node[1])
        entry = {
            "footprint": footprint_id,
            "reference": reference,
            "placement": [sx.dumps(item) for item in node[2:] if isinstance(item, list)],
        }
        report["models"].append(entry)
        match = re.fullmatch(r"\$\{KICAD(?:\d+_)?3DMODEL_DIR\}/(.+)", reference)
        relative = Path(match[1]) if match else None
        if (relative is None or relative.is_absolute() or relative.drive or ".." in relative.parts
                or relative.suffix.lower() not in {".step", ".stp", ".wrl"}):
            report["issues"].append(f"Unresolved library reference: {reference}")
            continue
        # Some KiCad releases ship the identical library model under its STEP
        # counterpart while the master footprint still references the WRL.
        paths = [relative.with_suffix(".step"), relative] if relative.suffix.lower() == ".wrl" else [relative]
        for candidate in paths:
            try:
                source = locate_model(candidate)
            except FileNotFoundError:
                continue
            payload = source.read_bytes()
            destination = Path("kicad_models") / candidate
            write_changed(data / destination, payload)
            entry.update(file=destination.as_posix(), sha256=hashlib.sha256(payload).hexdigest())
            break
        else:
            report["issues"].append(f"Model file unavailable: {reference}")


def collect_pinned_step(definition, data, report):
    step = definition.get("kicad_step")
    if not step or any(model.get("file") for model in report["models"]):
        return
    relative = Path("kicad_models") / KICAD_STEP_URL.fullmatch(step["url"])[1]
    path = data / relative
    entry = {"footprint": definition["kicad"]["machine_solder"], "reference": step["url"]}
    report["models"].append(entry)
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != step["sha256"]:
        try:
            with urlopen(step["url"], timeout=20) as response:
                payload = response.read(64 * 1024 * 1024 + 1)
        except OSError as error:
            report["issues"].append(f"KiCad STEP download unavailable: {error}")
            return
        if not payload.startswith(b"ISO-10303-21;") or hashlib.sha256(payload).hexdigest() != step["sha256"]:
            report["issues"].append("KiCad STEP failed format or checksum verification")
            return
        write_changed(path, payload)
    entry.update(file=relative.as_posix(), sha256=step["sha256"])


def publish(directory, root=ROOT):
    directory = Path(directory).resolve()
    root = Path(root).resolve()
    if directory.parent != root / "parts":
        raise ValueError("Expected a generated component folder under parts/")
    source = root / SOURCE / directory.name / "working.yaml"
    definition = read_definition(source)
    working = yaml.safe_load((directory / "working.yaml").read_bytes())
    if working.get("zcode_part_source") != definition["zcode_part_source"]:
        raise ValueError("The generated part does not belong to this YAML definition")
    data = directory / "data"
    manifest = data / "intake_assets.yaml"
    previous = yaml.safe_load(manifest.read_bytes()) if manifest.exists() else {}
    report = {
        "part_id": directory.name, "definition": definition["zcode_part_source"],
        "models": [], "issues": [], "license_url": "https://www.kicad.org/libraries/license/",
    }
    pdf = source.with_name("datsheet.pdf")
    if pdf.is_file():
        write_changed(data / "datasheet.pdf", pdf.read_bytes())
        report["datasheet"] = "datasheet.pdf"
    elif previous.get("datasheet") == "datasheet.pdf":
        (data / "datasheet.pdf").unlink(missing_ok=True)

    selections = definition["kicad"]
    footprints = list(dict.fromkeys(filter(None, (selections["machine_solder"], selections["hand_solder"]))))
    if not footprints:
        report["issues"].append("No verified KiCad footprint selected")
    masters = None
    if footprints or selections["symbol"]:
        try:
            masters = Masters()
        except FileNotFoundError as error:
            report["issues"].append(str(error))
    if masters is None:
        output = data / "kicad"
        prior = output / "manifest.json"
        if prior.is_file():
            old = json.loads(prior.read_text(encoding="utf-8"))
            retire_obsolete(output, [asset["file"] for asset in old["assets"]], [])
        write_report(output / "manifest", {
            "format_version": 1, "oomp_id": directory.name, "status": "needs_review",
            "assets": [], "issues": report["issues"].copy(),
        })
        write_changed(output / "README.md", "# KiCad assets\n\nSee the [availability report](manifest.yaml).\n")
    else:
        build_part(directory, masters=masters, candidates={})
        if definition.get("kicad_land_pattern") == "opsco_sk6805_ec15":
            report["issues"].append("No verified EC15 STEP. The larger SK6805 model is incompatible.")
        else:
            for footprint in footprints:
                collect_models(footprint, masters, data, report)
    collect_pinned_step(definition, data, report)
    active = {row["file"] for row in report["models"] if "file" in row}
    for old in previous.get("models", []):
        filename = old.get("file")
        if filename and filename not in active:
            stale = (data / filename).resolve()
            if stale.is_relative_to((data / "kicad_models").resolve()) and stale.is_file():
                stale.unlink()
    report["model_status"] = ("partial" if report["issues"] else "available") if active else "unavailable"
    if os.environ.get('_OOMP_DEFER_3D') == '1':
        report['render_deferred'] = True
        result = existing_render(previous, directory)
    else:
        write_changed(manifest, yaml.safe_dump(report, sort_keys=False, allow_unicode=True))
        result = render_intake_with_mat(working, report, directory)
    report['display_render'] = result
    write_changed(manifest, yaml.safe_dump(report, sort_keys=False, allow_unicode=True))
    if result.get('status') == 'placeholder':
        working['intake_render'] = result
    else:
        working.pop('intake_render', None)
    write_changed(directory / 'working.yaml', yaml.safe_dump(working, sort_keys=False, allow_unicode=True))
    return report


def existing_render(previous, directory):
    """Preserve published links without treating a deferred job as a fresh render."""
    result = previous.get('display_render')
    if previous.get('part_id') != directory.name or not isinstance(result, dict):
        return {'status': 'deferred'}
    if result.get('status') == 'placeholder':
        folder = directory / 'data/intake_render'
        if not all((folder / name).is_file() for name in ('render.png', 'preview.webp', 'manifest.json', 'scene.blend')):
            return {'status': 'deferred'}
    elif (result.get('status') not in ('detailed', 'detailed_existing')
          or not (directory / 'data/display_render/render.png').is_file()):
        return {'status': 'deferred'}
    result = result.copy()
    for key in ('mat_image', 'mat_preview', 'pinout_image', 'pinout_preview'):
        if result.get(key) and not (directory / result[key]).is_file():
            result.pop(key)
    return result


def render_intake_with_mat(working, report, directory):
    """Remember a new studio render across retries until its mat succeeds."""
    from kicad_agents.intake_render import run as render_intake
    directory = Path(directory)
    data = directory / 'data'
    studio = data / 'display_render' / 'render.png'
    pending = data / '.new-intake-mat-pending'
    had_studio_render = (studio.is_file() or (data / 'intake_render' / 'render.png').is_file()
                         or bool(working.get('model_3d') or working.get('display_render')))
    if not had_studio_render:
        data.mkdir(parents=True, exist_ok=True)
        pending.touch(exist_ok=True)
    result = render_intake(working, report, directory)
    if (result['status'] in ('detailed', 'detailed_existing') and working.get('display_render')
            and (data / 'display_render' / 'manifest.json').is_file()):
        from kicad_agents.mat_render_action import build as render_mat
        render_mat(directory)
        result['mat_image'] = 'data/display_render/mat.png'
        from kicad_agents.pinout_render_action import build as render_pinout
        if (data / 'kicad').is_dir() and render_pinout(directory):
            result['pinout_image'] = 'data/display_render/pinout.png'
            result['pinout_preview'] = 'data/display_render/pinout_preview.webp'
    if result['status'] == 'placeholder':
        from kicad_agents.intake_mat_render import build as render_intake_mat
        render_intake_mat(directory, working)
        result['mat_image'] = 'data/intake_render/mat.png'
        result['mat_preview'] = 'data/intake_render/mat_preview.webp'
    pending.unlink(missing_ok=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kwargs", required=True)
    publish(json.loads(parser.parse_args().kwargs)["directory"])
