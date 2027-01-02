"""Publish independent drawing views after KiCad, before the part README."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from helper.dimension import engineering as draw
from helper.dimension import classic, reviewed, profiles
from helper.dimension.land_pattern import LandPattern
from kicad_agents.contact_sheet import build_contact_sheet
from kicad_agents.kicad_render_action import find_inkscape, run_command, write_changed

TITLES = {"identification": "Identification", "dimensions": "Reference dimensions",
          "placement": "Placement", "pad_map": "Pad numbers", "pins": "Pin schedule",
          "a4": "A4 drawing"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sources(directory, part):
    cad = directory / "data/kicad"
    path = cad / "manifest.json"
    if not path.is_file() or part.get("pcb_mountable") is False:
        return {}, [], "No PCB assets", "not_applicable" if part.get("pcb_mountable") is False else "missing"
    manifest = json.loads(path.read_text(encoding="utf8"))
    if manifest.get("oomp_id") != directory.name:
        raise ValueError("KiCad manifest belongs to another component")
    assets = {}
    for asset in manifest["assets"]:
        file = (cad / asset["file"]).resolve()
        if not file.is_relative_to(cad.resolve()) or digest(file.read_bytes()) != asset["sha256"]:
            raise ValueError("Unverified KiCad drawing input")
        assets[asset["kind"]] = file
    units = []
    if "symbol" in assets:
        units = sorted(f for f in cad.glob("kicad_symbol_unit_*.png")
                       if re.fullmatch(r"kicad_symbol_unit_\d+", f.stem) and f.with_suffix(".svg").is_file())
    return assets, units, digest(path.read_bytes()), manifest["status"]


def _land(part, footprint, gaps):
    if part.get("pcb_mountable") is False:
        gaps["placement"] = "Off-board part. No footprint required."
    elif not footprint:
        gaps["placement"] = "No selected copper pattern"
    elif part.get("diagram_geometry_unverified"):
        gaps["placement"] = "Explicit geometry hold"
    else:
        try:
            return LandPattern(footprint.read_text(encoding="utf8"))
        except NotImplementedError as exc:
            gaps["placement"] = str(exc)


def prepare(part, footprint=None, status="missing", *, evidence=None):
    views = {"identification": draw.identification(part)}
    gaps = {}
    pins = part.get("pins") or {}
    if isinstance(pins, dict) and pins and all(isinstance(p, dict) and p.get("number") is not None
                    and str(p["number"]).strip() and p.get("name")
                    for p in pins.values()):
        views["pins"] = draw.pin_table(part)
    else:
        gaps["pins"] = "No complete logical pin schedule"
    land = _land(part, footprint, gaps)
    if land:
        views["placement"] = draw.placement(part, land, False)
        if land.numbers:
            views["pad_map"] = draw.placement(part, land, True)
        else:
            gaps["pad_map"] = "No numbered copper pads"
        if status != "complete":
            gaps["pinout"] = f"CAD status {status}. Verify symbol and footprint together."
        elif "pins" not in views or land.numbers != {str(p["number"]) for p in pins.values()}:
            gaps["pinout"] = "PCB numbers and documented pins differ. Keep the views separate."
    d = draw.measures(part)
    try:
        profile = profiles.resolve(part)
        if profile and evidence is not None:
            evidence.update(profile=profile.title, reference=profile.reference,
                            note=profile.note, sources=profile.sources)
    except ValueError as exc:
        gaps["dimensions"] = str(exc)
        return views, gaps, land.coordinates() if land else ""
    if profile or draw.has_envelope(part, d):
        views["dimensions"] = draw.dimensions(part, land, profile)
        views["a4"] = draw.engineering_sheet(part, land, "pinout" in gaps, profile)
    else:
        gaps["dimensions"] = ("Explicit geometry hold" if part.get("diagram_geometry_unverified")
                              else "Unverified legacy default" if profiles.is_default(part)
                              else "Missing positive length or width in dimensions_mm")
    return views, gaps, land.coordinates() if land else ""


def _export(folder, views, cells, title):
    inkscape = find_inkscape()
    for key, svg in views.items():
        (folder / f"{key}.svg").write_text(svg, encoding="utf8")
    run_command([inkscape, "--export-area-page", "--export-type=png", "--export-width=1600",
                 *(folder / f"{key}.svg" for key in views)])
    if "a4" in views:
        run_command([inkscape, "--export-area-page", "--export-type=pdf", folder / "a4.svg"])
        if not (folder / "a4.pdf").read_bytes().startswith(b"%PDF-"):
            raise ValueError("A4 PDF export failed")
    for key in views:
        path = folder / f"{key}.png"
        with Image.open(path) as image:
            image.load()
            if image.convert("L").getextrema()[0] > 200:
                raise ValueError(f"Blank drawing {key}")
            image.thumbnail((300, 300), Image.Resampling.LANCZOS)
            image.save(folder / f"{key}_300.png")
    build_contact_sheet(draw.compact(title, 50),
                        [(TITLES[k], folder / f"{k}.png") for k in views] + cells,
                        folder / "contact_sheet.png", title="Component drawings")


def _sync_classic(directory, part, manifest, old):
    """Repair compatibility slots even on a cache hit, without rerasterizing."""
    from kicad_agents.component_svg_action import build_diagram_contact_sheet

    data = directory / "data"
    changed = old.get("dimension_route") != manifest["dimension_route"]
    for extra, key in classic.VIEWS.items():
        for suffix in classic.SUFFIXES:
            name = key + suffix
            path = data / ("working_svg_" + extra + suffix)
            expected = manifest["outputs"].get(name)
            current = digest(path.read_bytes()) if path.is_file() else None
            if expected and current != expected:
                write_changed(path, (data / "drawings" / name).read_bytes())
                changed = True
            elif (not expected and current and old.get("dimension_route")
                  and current == old.get("outputs", {}).get(name)):
                # Retire only a byte-identical copy made by this bridge.
                path.unlink()
                changed = True
    sheet = build_diagram_contact_sheet(
        directory, directory.name, directory / "working.yaml", working_yaml=part,
        force=changed, hide_dimensions="dimensions" not in manifest["views"])
    if sheet and manifest is not old:
        manifest["classic_sheet_sha256"] = digest(sheet.read_bytes())
    elif not sheet and old.get("classic_sheet_sha256"):
        # A dimension-only contact sheet would otherwise survive a new hold.
        path = data / "working_svg_contact_sheet.png"
        if path.is_file() and digest(path.read_bytes()) == old["classic_sheet_sha256"]:
            path.unlink()


def build(directory, force=False):
    directory = Path(directory).resolve()
    part = yaml.load((directory / "working.yaml").read_bytes(),
                     Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    if part.setdefault("id", directory.name) != directory.name:
        raise ValueError("Part ID does not match folder")
    route, reason = classic.select(part) if classic.enabled(part) else ("", "")
    definition = part.get("zcode_part_source")
    review = None
    if not definition and route not in (classic.HELD, classic.REFERENCE):
        review = reviewed.reviewed_dimensions(part)
        if not review:
            raise ValueError("Use the dedicated legacy drawing action for this part")
        # Never inherit generated fallback dimensions from a classic record.
        part = dict(part, dimensions_mm=review["dimensions_mm"], drawing_note=review["note"])
    definition = definition or f"parts_source/{directory.name}/working.yaml"
    evidence, views, gaps = {}, {}, {}
    coordinates, cells = "", []
    if route == classic.HELD and not part.get("zcode_part_source"):
        assets, units, source, status = {}, [], "", None
    else:
        assets, units, source, status = sources(directory, part)
    variant = next((k for k in ("machine_solder", "hand_solder") if k in assets), None)
    if status is None:
        gaps["dimensions"] = reason
    elif route == classic.REFERENCE:
        # Show independently verified copper on the sheet. Never infer package
        # dimensions or pin functions from that pattern.
        units = []
        profile = classic.envelope(part)
        land = _land(part, assets.get(variant), gaps)
        views["dimensions"] = draw.dimensions(part, profile=profile)
        views["a4"] = draw.engineering_sheet(part, land, pin_warning=True, profile=profile)
        evidence.update(profile=profile.title, reference=profile.reference,
                        note=profile.note, sources=profile.sources)
    else:
        views, gaps, coordinates = prepare(part, assets.get(variant), status, evidence=evidence)
        if review and review.get("profile") and not evidence:
            raise ValueError("Reviewed profile no longer resolves")
        cells = [(f"Symbol unit {p.stem.split('_')[-1]}", p) for p in units]
        if not cells:
            gaps["schematic"] = "No published KiCad symbol view"
    target = directory / "data/drawings"
    path = target / "manifest.json"
    old = json.loads(path.read_text(encoding="utf8")) if path.is_file() else {}
    if old and old.get("id") != directory.name:
        raise ValueError("Drawing manifest belongs to another component")
    # Hash rendered SVGs, not just inputs. Geometry, dimensions, and styling
    # changes all invalidate the cache, without rewriting unchanged images.
    signature = digest(json.dumps([views, gaps, coordinates, source, evidence, definition, route,
                                   part.get("dimension_reference"), part.get("drawing_handoff"),
                                   digest(Path(__file__).read_bytes()),
                                   digest(Path(build_contact_sheet.__code__.co_filename).read_bytes()),
                                   [digest(p.read_bytes()) for p in units]],
                                  sort_keys=True, default=str).encode())
    if (not force and old.get("id") == directory.name and old.get("inputs") == signature
            and old.get("views") == list(views) and isinstance(old.get("outputs"), dict)
            and (old["outputs"] or not views)
            and all(Path(name).name == name and (target/name).is_file()
                    and digest((target/name).read_bytes()) == sha for name, sha in old["outputs"].items())):
        if route:
            _sync_classic(directory, part, old, old)
        return old
    with tempfile.TemporaryDirectory(prefix="oomp-drawing-") as temp:
        folder = Path(temp)
        if views:
            _export(folder, views, cells, draw.identity(part)[1])
        if coordinates:
            (folder / "pads.csv").write_bytes(coordinates.encode("utf8"))
        outputs = {}
        for item in sorted(folder.iterdir()):
            if item.suffix not in (".png", ".svg", ".pdf", ".csv"):
                continue
            data = item.read_bytes()
            outputs[item.name] = digest(data)
            write_changed(target / item.name, data)
    # Only retire unchanged outputs owned by this step. Never delete legacy art.
    for name, sha in old.get("outputs", {}).items():
        if (name not in outputs and Path(name).name == name
                and (name == "pads.csv" or Path(name).stem.removesuffix("_300") in TITLES)
                and (target/name).is_file() and digest((target/name).read_bytes()) == sha):
            (target/name).unlink()
    manifest = dict(id=directory.name, inputs=signature, views=list(views), footprint=variant,
                    definition=definition, cad_manifest_sha256=source if assets else None,
                    cad_status=status, symbols=[p.name for p in units], gaps=gaps, outputs=outputs,
                    reference="dimensions_mm and KiCad front view have independent axes. See drawing_handoff in working.yaml for estimates and assembly restrictions. Pad centres use the footprint origin, +X right, +Y down. Pad and drill sizes precede rotation.")
    if evidence:
        manifest.update(profile=evidence, dimension_source=evidence["reference"])
    if review:
        manifest.update(dimension_source=reviewed.SOURCE, reference=review["reference"] + " " + review["note"]
                        + " PCB and body axes are independent. Pad centres use KiCad +X right, +Y down.")
        if evidence:
            manifest["dimension_source"] = evidence["reference"]
    if route:
        manifest["dimension_route"] = route
        if status is None:
            manifest.pop("cad_status")
            manifest["reference"] = reason
        elif route == classic.REFERENCE:
            manifest["reference"] = evidence["note"] + " " + manifest["reference"]
        _sync_classic(directory, part, manifest, old)
    write_changed(path, json.dumps(manifest, indent=2, sort_keys=True)+"\n")
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.add_mutually_exclusive_group(required=True)
    args.add_argument("--kwargs", type=json.loads)
    args.add_argument("--part")
    options = parser.parse_args()
    if options.part:
        if not re.fullmatch("[a-z0-9_]+", options.part):
            parser.error("Expected a catalogue ID")
        result = build(ROOT/"parts"/options.part)
    else:
        result = build(options.kwargs["directory"], options.kwargs.get("regenerate_pngs") in (True, "true", "True", "1"))
    print(result["id"], result["views"], result["gaps"])
