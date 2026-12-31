"""Verify PDF-backed entries or one explicitly reviewed listing with a captured drawing. Default to a dry run."""
import argparse
import json
import os
from pathlib import Path
from hashlib import sha256
import subprocess
from tempfile import TemporaryDirectory

import yaml

from check_scenes import HERE, RECIPES, ROOT, REUSED, catalogue_record, marking_evidence
from progress import indexes, placement_notes, replace_file
from kicad_agents.ranked_work import registration


def check_listing(folder, meta, recipe):
    """Require distinct local product and drawing captures for the manual path."""
    if (meta["source_url"] is not None or not recipe["model"].get("listing_bridge_sha256")
            or recipe["marking"]["evidence"]["page"] is not None
            or recipe["marking"]["policy"] != "unmarked_illustration"
            or meta["listing"] == meta["online_drawing"]):
        raise ValueError("Expected a reviewed listing and separate drawing without a PDF page")
    for stem, field in (("product", "listing"), ("pinout", "online_drawing")):
        capture = json.loads((folder / (stem + ".json")).read_bytes())
        # Keep original manufacturer drawing bytes, including WebP diagrams.
        allowed = {"product.jpg"} if stem == "product" else {"pinout.jpg", "pinout.webp", "pinout.png"}
        if (capture["file"] not in allowed or not meta[field].startswith("https://")
                or capture["url"] != meta[field]
                or sha256((folder / capture["file"]).read_bytes()).hexdigest() != capture["sha256"]):
            raise ValueError(f"Recheck {stem} capture")


def review_order(rank, order, component, recipes, reviewed_listing):
    folder = HERE / "evidence" / rank
    manifest = "listing.json" if reviewed_listing else "datasheet.json"
    meta = json.loads((folder / manifest).read_bytes())
    keys = [key for key, r in recipes.items() if r.get("represented_mpn") == order]
    if meta["heading"] != order or len(keys) != 1:
        raise ValueError(f"Expected one matching recipe and capture for {rank} {order}, got {keys}")
    key, = keys
    part = yaml.safe_load((ROOT / catalogue_record(rank, key)).read_bytes())
    notes = placement_notes(folder, rank, key, part)
    ev = marking_evidence(rank, recipes[key], part)
    if rank in REUSED:
        notes = dict(notes, marking=ev["rule"])
    if not all(notes.get(k, "").strip() for k in ("board_evidence", "assembly", "marking")):
        raise ValueError(f"Missing review notes for {rank}")
    marking = recipes[key]["marking"]
    text, page = marking["text"], ev["page"]
    policy = marking["policy"]
    if (policy not in {"verified_literal", "illustrative_literal", "unmarked_illustration"}
            or not isinstance(text, str)
            or (text != "" if policy == "unmarked_illustration" else not text.strip())):
        raise ValueError(f"Review marking policy and text for {rank}")
    if reviewed_listing:
        check_listing(folder, meta, recipes[key])
    elif type(page) is not int or not 1 <= page <= meta["pages"]:
        raise ValueError(f"Check physical page for {rank}")
    source = "captured drawing" if reviewed_listing else f"p. {page}"
    print(f"{rank} {component} -> {order} / {policy} {text!r} {source}")
    print(notes["marking"])
    print(notes["board_evidence"], notes["assembly"], flush=True)
    return [order, text, page]


def select(requests, guide, current, research, recipes, reviewed_listing=False, extra_orders=None):
    extra_orders = extra_orders or {}
    if extra_orders and (len(requests) != 1 or reviewed_listing):
        raise ValueError("Review variants for one PDF-backed rank at a time")
    proposed = {}
    for rank, order in requests:
        if rank not in guide or rank in proposed:
            raise ValueError(f"Unknown or repeated rank {rank}")
        if rank in research and rank not in current:
            raise ValueError(f"Resolve the research hold on {rank} separately")
        folder = HERE / "evidence" / rank
        found = {p.name[len(rank):] for p in folder.parent.glob(rank + "*")
                 if p.is_dir() and p.name[len(rank):].isalpha()}
        if found != set(extra_orders):
            raise ValueError(f"Review all variants together for {rank}")
        group = {"": order, **extra_orders}
        if len(set(group.values())) != len(group):
            raise ValueError("Each variant needs a distinct order")
        value = {suffix: review_order(rank + suffix, mpn, guide[rank], recipes, reviewed_listing)
                 for suffix, mpn in group.items()}
        if rank in current and current[rank] != value:
            raise ValueError(f"Refusing to overwrite the decision on {rank}")
        proposed[rank] = value
    return proposed


def append_recipe(raw, key, recipe):
    # Preserve the existing multi-megabyte file, including its formatting.
    updated = raw.rstrip()[:-1].rstrip() + b"," + json.dumps(
        {key: recipe}, indent=2, ensure_ascii=False)[1:].encode() + b"\n"
    previous = json.loads(raw)
    if key in previous or json.loads(updated) != {**previous, key: recipe}:
        raise ValueError(f"Cannot append {key}")
    return updated


def finish(requests, record=False, step_draft=None, drawing_id=None, reviewed_listing=False, variants=(), worker=None):
    if variants and (len(requests) != 1 or reviewed_listing or step_draft):
        raise ValueError("Review variants for one PDF-backed rank at a time")
    extra_orders = {}
    for suffix, mpn, _ in variants:
        if not (suffix.isascii() and suffix.isalpha() and suffix.islower()) or suffix in extra_orders:
            raise ValueError(f"Invalid or repeated variant suffix {suffix!r}")
        extra_orders[suffix] = mpn
    if reviewed_listing and (not drawing_id or step_draft or len(requests) != 1):
        raise ValueError("Review one listing with --drawing-id")
    from check_cad import check
    exe = os.environ.get("OOMP_DETAILED_RENDER_PYTHON") or ROOT / "tmp/intake_render_env/Scripts/python.exe"
    orders = HERE / "orders.json"
    research = HERE / "research.json"
    guide_path, = HERE.glob("oomp_*_full.json")
    guide = json.loads(guide_path.read_bytes())
    snapshot = {p: p.read_bytes() for p in (orders, research, RECIPES)}
    current = json.loads(snapshot[orders])
    recipes = json.loads(snapshot[RECIPES])
    new_recipe = None
    inputs = [(requests[0][1], drawing_id)] if step_draft or drawing_id else []
    inputs.extend((mpn, key) for _, mpn, key in variants)
    for expected_order, drawing_id in inputs:
        from kicad_agents.browser_research_agent import open_drawing
        if len(requests) != 1 or (step_draft and drawing_id):
            raise ValueError("Check one draft at a time")
        if step_draft:
            from step_recipe import build
            snapshot[step_draft] = step_draft.read_bytes()
            draft_id, recipe = build(yaml.safe_load(snapshot[step_draft]), recipes)
        else:
            from importlib import import_module
            from kicad_agents.intake_render import _REVIEWED_LED_RENDERERS
            adapter = import_module("kicad_agents." + _REVIEWED_LED_RENDERERS[drawing_id])
            draft_id, recipe = adapter.PART, adapter.recipe()
            if draft_id != drawing_id or (draft_id in recipes and recipes[draft_id] != recipe):
                raise ValueError("Check drawing identity and registered recipe")
            for source in (adapter, adapter.model, adapter.studio):
                path = Path(source.__file__)
                snapshot[path] = path.read_bytes()
        if recipe["represented_mpn"] != expected_order:
            raise ValueError("Draft differs from the requested order")
        if not reviewed_listing:
            with open_drawing(ROOT / recipe["marking"]["evidence"]["file"]) as doc:
                if not 1 <= recipe["marking"]["evidence"]["page"] <= doc.page_count:
                    raise ValueError("Check physical marking page against the local PDF")
        if draft_id not in recipes:
            new_recipe = append_recipe(new_recipe or snapshot[RECIPES], draft_id, recipe)
            recipes[draft_id] = recipe
    proposed = select(requests, {str(c["rank"]): c["component"] for c in guide["components"]},
                      current, json.loads(snapshot[research]), recipes, reviewed_listing, extra_orders)
    documents = {}
    selected_keys = set()
    reviews = ((base + suffix, entry[0]) for base, group in proposed.items()
               for suffix, entry in group.items())
    for rank, order in reviews:
        key, = [k for k, r in recipes.items() if r.get("represented_mpn") == order]
        selected_keys.add(key)
        record_path = ROOT / catalogue_record(rank, key)
        folder = HERE / "evidence" / rank
        manifest = "listing.json" if reviewed_listing else "datasheet.json"
        for path in (record_path, folder / manifest):
            snapshot[path] = path.read_bytes()
        if record:
            pdf = record_path.with_name("datasheet.pdf" if rank in REUSED else "datsheet.pdf")
            for path in [pdf, ROOT / recipes[key]["marking"]["evidence"]["file"], *folder.glob("*")]:
                if path.is_file():
                    documents[path] = sha256(path.read_bytes()).digest()
    # Fail cheaply on bad evidence before loading the renderer. A preview checks
    # only selected files. A recording also validates all shared index inputs.
    combined = current | proposed
    registry = combined if record else proposed
    outputs, counts = indexes({int(k): v for k, v in registry.items()}, recipes, selected_only=not record)
    check(list(proposed), orders=proposed, recipes=recipes)
    with TemporaryDirectory() as tmp:
        cmd = [exe, "-B", "-X", "utf8", Path(__file__).with_name("check_scenes.py"), "--proposed", *proposed]
        if inputs:
            draft_path = Path(tmp) / "recipe.json"
            draft_path.write_text(json.dumps({key: recipes[key] for key in selected_keys}), encoding="utf8")
            cmd.extend(["--draft", draft_path])
        subprocess.run(cmd, cwd=ROOT, input=json.dumps(proposed).encode(), check=True,
                       env=dict(os.environ, OOMP_RENDER_BACKEND="scalar"))
    if not record:
        print("Dry run. Selected entries checked. No queue or recipe writes.")
        return
    with registration(ROOT, HERE, proposed, worker):
        for path, before in snapshot.items():
            if path.read_bytes() != before:
                raise RuntimeError(f"{path} changed during validation. Retry with a single writer.")
        for path, digest in documents.items():
            if sha256(path.read_bytes()).digest() != digest:
                raise RuntimeError(f"{path} changed during validation. Recheck the evidence.")
        if new_recipe:
            replace_file(RECIPES, new_recipe)
        if combined != current:
            lines = [f'  "{k}": ' + json.dumps(v, ensure_ascii=False) for k, v in combined.items()]
            replace_file(orders, ("{\n" + ",\n".join(lines) + "\n}\n").encode())
        for path, data in outputs.items():
            replace_file(path, data)
        print("Recorded", counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--part", nargs=2, action="append", required=True, metavar=("RANK", "MPN"))
    parser.add_argument("--record", action="store_true", help="Record after all checks succeed")
    parser.add_argument("--worker", help="Owner of a submitted research claim")
    draft = parser.add_mutually_exclusive_group()
    draft.add_argument("--step-draft", type=Path, help="One reviewed simple IC STEP recipe in YAML")
    draft.add_argument("--drawing-id", help="Check a registered drawing studio adapter by exact ID")
    parser.add_argument("--reviewed-listing", action="store_true",
                        help="Manual exception with an independently captured product and drawing")
    parser.add_argument("--variant", nargs=3, action="append", default=[],
                        metavar=("SUFFIX", "MPN", "DRAWING_ID"),
                        help="Manually reviewed additional drawing for the same PDF-backed rank")
    args = parser.parse_args()
    finish(args.part, args.record, args.step_draft, args.drawing_id, args.reviewed_listing, args.variant, args.worker)
