"""Publish independently cached website squares after the component and KiCad actions."""
import argparse
import io
import json
from pathlib import Path
import re
import sys
import tempfile

from PIL import Image
import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from helper.dimension import squares
from kicad_agents.engineering_action import _land, digest, sources
from kicad_agents.kicad_render_action import find_inkscape, run_command, write_changed

VIEWS = ("pins", "dimensions", "schematic")
RASTER_VERSION = 1


def filenames(key):
    return tuple("working_svg_square_" + key + suffix for suffix in (".svg", ".png", "_300.png"))


def export(folder, views):
    for key, svg in views.items():
        (folder/f"{key}.svg").write_bytes(svg.encode())
    run_command([find_inkscape(), "--export-area-page", "--export-type=png", "--export-width=1200",
                 *(folder/f"{key}.svg" for key in views)])
    results = {}
    for key, svg in views.items():
        source, full, small = filenames(key)
        results[source] = svg.encode()
        results[full] = (folder/f"{key}.png").read_bytes()
        with Image.open(io.BytesIO(results[full])) as image:
            if image.size != (1200, 1200) or image.crop((0, 0, 1200, 1050)).convert("L").getextrema()[0] > 210:
                raise ValueError(f"Empty or invalid {key} square")
            thumbnail = io.BytesIO()
            image.convert("RGB").resize((300, 300), Image.Resampling.LANCZOS).save(thumbnail, "PNG")
            results[small] = thumbnail.getvalue()
    return results


def build(directory, force=False):
    directory = Path(directory).resolve()
    working = directory/"working.yaml"
    part = yaml.load(working.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    if part.setdefault("id", directory.name) != directory.name:
        raise ValueError("Part ID does not match folder")
    data = directory/"data"
    path = data/"square_manifest.json"
    old = json.loads(path.read_bytes()) if path.is_file() else {}
    if old and old.get("id") != directory.name:
        raise ValueError("Square manifest belongs to another part")
    assets, units, source, status = sources(directory, part)
    placement = {}
    land = _land(part, assets.get("machine_solder") or assets.get("hand_solder"), placement)
    views, gaps = squares.prepare(part, data, assets, units, land, placement.get("placement"), status)
    previous = old.get("outputs", {})

    def intact(name):
        return name in previous and (data/name).is_file() and digest((data/name).read_bytes()) == previous[name]

    changed, outputs, retired = {}, {}, []
    for key in VIEWS:
        files = filenames(key)
        if key not in views:
            retired.extend(name for name in files if intact(name))
        elif (force or old.get("raster_version") != RASTER_VERSION
              or previous.get(files[0]) != digest(views[key].encode()) or not all(map(intact, files))):
            changed[key] = views[key]
        else:
            outputs.update({name: previous[name] for name in files})
    if changed:
        with tempfile.TemporaryDirectory(prefix="oomp-square-") as temp:
            rendered = export(Path(temp), changed)
        for name, content in rendered.items():
            write_changed(data/name, content)
            outputs[name] = digest(content)
    for name in retired:
        (data/name).unlink()
    if (changed or retired) and (data/"working_svg_contact_sheet.png").exists():
        from kicad_agents.component_svg_action import build_diagram_contact_sheet
        build_diagram_contact_sheet(directory, directory.name, working, working_yaml=part, force=True)
    manifest = dict(id=directory.name, raster_version=RASTER_VERSION, views=list(views),
                    gaps=gaps, outputs=outputs, cad_status=status, cad_manifest_sha256=source if assets else None)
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
