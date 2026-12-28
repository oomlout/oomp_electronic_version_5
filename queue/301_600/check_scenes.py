"""Validate selected orders, taxonomy, PDF provenance and model geometry without rendering."""
import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import sys

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
RECIPES = ROOT / "source_file/display_render/recipes.json"
PARTS = {int(rank): variants for rank, variants in json.loads((HERE / 'orders.json').read_bytes()).items()}


REUSED = {"345": "electronic_ic_logic_analog_switch_qfn_14_nexperia_74hc4066bq"}


def catalogue_record(ref, key):
    if ref in REUSED and REUSED[ref] != key:
        raise ValueError(f"Reuse identity mismatch for {ref}")
    return Path("parts_source" if ref in REUSED else "config/zcode_part_details") / key / "working.yaml"


def check_switch(recipes):
    from unittest.mock import patch
    from kicad_agents import display_render as renderer
    from kicad_agents import display_render_nexperia_74hc4066bq as adapter
    from kicad_agents import display_render_nexperia_74hc4066bq_queue as queue
    if queue.prepare(recipes) != recipes[queue.PART]:
        raise ValueError("Recheck the 74HC4066BQ adapter")
    with patch.object(renderer, "locate_model", return_value=ROOT / queue.MODEL), \
            patch.object(renderer, "load_coloured_step", side_effect=lambda *_: adapter.model.build()):
        renderer.generate(queue.PART, check=True, force=True)


def variants(rank):
    for suffix, values in PARTS[rank].items():
        yield str(rank) + suffix, values


def check(ranks):
    from kicad_agents.display_render import generate
    from kicad_agents.intake_render import _REVIEWED_LED_RENDERERS

    recipes = json.loads(RECIPES.read_bytes())
    for rank in ranks or sorted(PARTS):
        for ref, (order, mark, page) in variants(rank):
            key, = [k for k, r in recipes.items() if r.get("represented_mpn") == order]
            r = recipes[key]
            model = r["model"]
            record = catalogue_record(ref, key)
            p = yaml.safe_load((ROOT / record).read_bytes())
            ev = r["marking"]["evidence"]
            if page is None:
                file = record
                meta = json.loads((HERE / "evidence" / ref / "listing.json").read_bytes())
                if (not model.get("listing_bridge_sha256") or meta["source_url"] is not None
                        or p.get("datasheet_url") or mark or ev["url"] != meta["listing"]):
                    raise ValueError(f"Invalid listing evidence for {ref}")
            else:
                file = HERE / "evidence" / ref / "datasheet.pdf" if ref in REUSED else record.with_name("datsheet.pdf")
                meta = json.loads((HERE / "evidence" / ref / "datasheet.json").read_bytes())
                if not 1 <= page <= meta["pages"]:
                    raise ValueError(f"Invalid evidence page for {ref}")
            if (meta["heading"] != order or p["part_number_manufacturer"] != order
                    or p["manufacturer"] != r["represented_manufacturer"]
                    or not p["taxonomy_14"] or not p["taxonomy_15"]
                    or p.get("datasheet_url") != meta["source_url"] or (ev.get("url") if ref in REUSED else p["product_url"]) != meta["listing"]
                    or (ref not in REUSED and ev["file"] != file.as_posix()) or ev["source_record"] != record.as_posix()
                    or (ref not in REUSED and ev["sha256"] != meta["sha256"])
                    or sha256((ROOT / ev["file"]).read_bytes()).hexdigest() != ev["sha256"] or sha256((ROOT / file).read_bytes()).hexdigest() != meta["sha256"]
                    or page != ev["page"]
                    or mark != r["marking"]["text"] or (ref not in REUSED and p["drawing_handoff"]["marking"] != ev["rule"])):
                raise ValueError(f"Recheck definition and drawing for {ref}")
            if r["family"] == "radial_aluminum_capacitor":
                from kicad_agents.display_render_radial import generate as check_radial
                from math import pi
                sleeve = model["radial_stretch"]
                height = sleeve["upper_z"] - sleeve["lower_z"] + sleeve["extra_height"]
                marking = r["marking"]
                if (not mark or not 0 < marking["maximum_width_mm"] <= 0.8 * pi * sleeve["radius"]
                        or not 0 < marking["maximum_height_mm"] <= 0.7 * height):
                    raise ValueError(f"Check curved marking dimensions for {ref}")
                check_radial(key, check=True, force=True)
                print(ref, key, "checked", flush=True)
                continue
            if mark:
                marking = r["marking"]
                scale = model.get("display_scale_xyz", [1, 1, 1])
                x, y, _ = [a*b for a, b in zip(model["expected_bounds_mm"], scale, strict=True)]
                w, h = marking["maximum_width_mm"], marking["maximum_height_mm"]
                if "text_regions_mm" in marking:
                    from helper.render.studio.textures import marking_regions
                    marking_regions(marking, mark, [x, y])
                angle = marking.get("rotation_degrees", 0)
                if angle in (90, 270):
                    w, h = h, w
                if (angle not in (0, 90, 180, 270) or not 0 < w <= x * .70 or not 0 < h <= y * .75
                        or w + 2 * abs(marking.get("offset_x_mm", 0)) > x
                        or h + 2 * abs(marking.get("offset_y_mm", 0)) > y):
                    raise ValueError(f"Rank {rank} marking exceeds the studio projection area")
            if ref == "345":
                check_switch(recipes)
            elif "studio_bridge_sha256" in model:
                adapter = import_module("kicad_agents." + _REVIEWED_LED_RENDERERS[key])
                if adapter.PART != key or adapter.recipe() != r:
                    raise ValueError(f"Recheck model adapter for {ref}")
                adapter.studio.run(adapter.model, adapter.__file__)
            else:
                generate(key, check=True, force=True)
            print(ref, key, "checked", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ranks", type=int, nargs="*")
    check(parser.parse_args().ranks)
