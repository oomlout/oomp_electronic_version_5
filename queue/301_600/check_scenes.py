"""Validate selected orders, taxonomy, PDF provenance and model geometry without rendering."""
import argparse
from hashlib import sha256
from importlib import import_module
import json
import os
import re
from pathlib import Path
import sys

import yaml

HERE = Path(__file__).resolve().parent
batch = os.environ.get("OOMP_RANKED_BATCH", HERE.name)
if batch not in ("301_600", "601_1100") and not (
        re.fullmatch(r"[1-9][0-9]*_[1-9][0-9]*", batch)
        and (HERE.parent / batch / "ranked_batch.json").is_file()):
    raise ValueError(f"Unsupported ranked writer batch {batch!r}. Check the batch launcher.")
HERE = HERE.parent / batch
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from kicad_agents.ranked_intake import check_guide
check_guide(HERE, HERE / f"oomp_{batch}_full.json")
RECIPES = ROOT / "source_file/display_render/recipes.json"
PARTS = {int(rank): variants for rank, variants in json.loads((HERE / 'orders.json').read_bytes()).items()}


REUSED = {"345": "electronic_ic_logic_analog_switch_qfn_14_nexperia_74hc4066bq",
          "489": "electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_6_pin_jst_bm06b_srss_tb",
          "1097": "electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_6_pin_jst_bm06b_srss_tb",
          "640": "electronic_diode_schottky_sod_323_infineon_bat60a",
          "1026": "electronic_ic_logic_quad_bus_buffer_tri_state_soic_14_texas_instruments_sn74ahc125dr"}


def marking_evidence(ref, recipe, part):
    marking = recipe["marking"]
    ev = marking["evidence"]
    if ref == "877":
        # The original BME680 adapter describes the drawing and marking in prose.
        if (recipe["represented_mpn"] != "BME680" or marking["text"] != "S"
                or ev["document"] != "Bosch BST-BME680-DS001-00 pp. 43, 45: package and mass production type S"
                or part["drawing_handoff"]["marking_source"] != "datsheet.pdf p. 45"):
            raise ValueError("Recheck BME680 vent, pin one and production mark")
        return dict(ev, page=45, rule=part["drawing_handoff"]["marking"])
    if ref == "804":
        # This adapter predates ranked intake. Its source record is the
        # original browser capture next to the definition, not working.yaml.
        folder = catalogue_record(ref, "electronic_sensor_ambient_light_phototransistor_0603_everlight_als_pt19_315c_l177_tr8").parent
        capture = folder / "research/capture.yaml"
        meta = yaml.safe_load((ROOT / capture).read_bytes())
        if (recipe["represented_mpn"] != "ALS-PT19-315C/L177/TR8"
                or ev["document"] != "Everlight ALS-PT19-315C/L177/TR8 datasheet pp. 1–2"
                or ev["source_record"] != capture.as_posix()
                or ev["sha256"] != meta["sha256"]
                or meta["source_url"] != part["datasheet_url"]
                or meta["listing"] != part["product_url"]):
            raise ValueError("Recheck ALS-PT19 pin orientation and drawing")
        return dict(ev, page=2, rule=part["drawing_handoff"]["marking"])
    if ref in {"640", "1026"}:
        # Legacy recipes pin a review note. Also bind each mark to the
        # exact local manufacturer PDF and its physical order-table page.
        order, document, code, page, digest = {
            "640": ("BAT60A", "Infineon BAT60A datasheet, pages 1 and 5", "3", 1,
                    "86aba710f6c93de0927f27879d199188f6227d87f497f179ebf7b9d43be654a0"),
            "1026": ("SN74AHC125DR", "TI SOIC-14 logic marking and package review", "AHC125", 18,
                     "565a650f460f381dae21028d75917f873bc96a896090846a3462828e8762f9c3"),
        }[ref]
        pdf = ROOT / "parts_source" / REUSED[ref] / "datasheet.pdf"
        if (ev["document"] != document
                or recipe["marking"]["text"] != code or sha256(pdf.read_bytes()).hexdigest() != digest
                or sha256((HERE / "evidence" / ref / "datasheet.pdf").read_bytes()).hexdigest() != digest):
            raise ValueError(f"Recheck {order} code and source PDF at rank {ref}")
        return dict(ev, page=page, url=part["product_url"], rule=recipe["marking"]["appearance_status"])
    if ref in {"489", "1097"}:
        # This earlier recipe cites a review note and describes the page in prose.
        if ev["document"] != "JST SH family drawing, page 3":
            raise ValueError("Recheck JST top-entry page")
        return dict(ev, page=3, url=part["product_url"], rule=marking["appearance_status"])
    return ev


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


def variants(rank, parts=PARTS):
    for suffix, values in parts[rank].items():
        yield str(rank) + suffix, values


def check(ranks, parts=PARTS):
    from kicad_agents.display_render import generate
    from kicad_agents.intake_render import _REVIEWED_LED_RENDERERS

    recipes = json.loads(RECIPES.read_bytes())
    for rank in ranks or sorted(parts):
        for ref, (order, mark, page) in variants(rank, parts):
            key, = [k for k, r in recipes.items() if r.get("represented_mpn") == order]
            r = recipes[key]
            model = r["model"]
            record = catalogue_record(ref, key)
            p = yaml.safe_load((ROOT / record).read_bytes())
            ev = marking_evidence(ref, r, p)
            if page is None:
                file = record
                meta = json.loads((HERE / "evidence" / ref / "listing.json").read_bytes())
                if ref not in {"334", "403", "446"}:
                    folder = HERE / "evidence" / ref
                    capture = json.loads((folder / "product.json").read_bytes())
                    if (capture["file"] != "product.jpg" or capture["url"] != meta["listing"]
                            or sha256((folder / "product.jpg").read_bytes()).hexdigest() != capture["sha256"]):
                        raise ValueError(f"Recheck product capture for {ref}")
                if ref == "334":
                    capture = meta["capture"]
                    photo = HERE / "evidence" / ref / "listing.jpg"
                    if (capture["file"] != photo.name or capture["source_url"] != meta["listing"]
                            or sha256(photo.read_bytes()).hexdigest() != capture["sha256"]):
                        raise ValueError(f"Recheck product listing capture for {ref}")
                if ref in {"403", "446"}:
                    pages = meta["screenshots"]["pages"]
                    required = {5, 26, 123, 124, 125, *range(212, 217)} if ref == "403" else set(range(1, 9))
                    if set(pages) != {str(k) for k in required}:
                        raise ValueError(f"Recheck captured page coverage for {ref}")
                    for k, capture in pages.items():
                        photo = HERE / "evidence" / ref / f"source-{k}.jpg"
                        if (capture["file"] != photo.name or f"/{k}/" not in capture["url"]
                                or sha256(photo.read_bytes()).hexdigest() != capture["sha256"]):
                            raise ValueError(f"Recheck captured page {k} for {ref}")
                # A reviewed online drawing can support a stock KiCad STEP. Keep
                # its evidence distinct from both a saved PDF and a bare listing.
                online = meta.get("online_drawing")
                if online and model.get("listing_bridge_sha256"):
                    # For drawing-backed custom geometry the adapter itself also
                    # verifies ONLINE_DRAWING and the exact reviewed footprint.
                    if (not online.startswith("https://") or online not in p["datasheet_note"]
                            or meta["document"] != ev["document"] or ev["document"] != p["datasheet_note"]
                            or not p["kicad"]["machine_solder"] or mark
                            or not model["relative_path"].endswith(".py")
                            or ev["file"] != record.as_posix()):
                        raise ValueError(f"Invalid custom drawing for {ref}")
                elif online:
                    if (not online.startswith("https://") or online != ev.get("drawing_url")
                            or online not in p["datasheet_note"] or not model["relative_path"].endswith(".step")
                            or ev["file"] != record.as_posix() or not p["kicad"]["machine_solder"]
                            or mark and r["marking"]["policy"] != "illustrative_literal"):
                        raise ValueError(f"Invalid online drawing for {ref}")
                elif not model.get("listing_bridge_sha256") or mark:
                    raise ValueError(f"Invalid listing model for {ref}")
                if (meta["source_url"] is not None or p.get("datasheet_url")
                        or ev["url"] != meta["listing"]):
                    raise ValueError(f"Invalid listing evidence for {ref}")
            else:
                file = HERE / "evidence" / ref / "datasheet.pdf" if ref in REUSED else record.with_name("datsheet.pdf")
                meta = json.loads((HERE / "evidence" / ref / "datasheet.json").read_bytes())
                if not 1 <= page <= meta["pages"]:
                    raise ValueError(f"Invalid evidence page for {ref}")
            source_record = record.parent / "research/capture.yaml" if ref == "804" else record
            if (meta["heading"] != order or p["part_number_manufacturer"] != order
                    or p["manufacturer"] != r["represented_manufacturer"]
                    or not p["taxonomy_14"] or not p["taxonomy_15"]
                    or p.get("datasheet_url") != meta["source_url"] or (ev.get("url") if ref in REUSED else p["product_url"]) != meta["listing"]
                    or (ref not in REUSED and ev["file"] != file.as_posix()) or ev["source_record"] != source_record.as_posix()
                    or (ref not in REUSED and ev["sha256"] != meta["sha256"])
                    or sha256((ROOT / ev["file"]).read_bytes()).hexdigest() != ev["sha256"] or sha256((ROOT / file).read_bytes()).hexdigest() != meta["sha256"]
                    or page != ev["page"]
                    or mark != r["marking"]["text"] or (ref not in REUSED and p["drawing_handoff"]["marking"] != ev["rule"])):
                raise ValueError(f"Recheck definition and drawing for {ref}")
            # Auxiliary drawings for the same part can carry the only
            # manufacturer marking key or the only dimensioned outline.
            auxiliary = {"362": {"family": 25}, "421": {"family": 598},
                         "443": {"family": 61}, "444": {"family": 61}, "464": {"family": 55},
                         "417": {"brief": 8}, "470": {"early": 19},
                         "405": {"marking": 1, "package": 1}, "411": {"package": 4, "family": 78}, "415": {"assembly": 15, "footprint": 1},
                         "424": {"package": 1, "assembly": 8}, "431": {"drawing": 2}, "452": {"package": 2, "footprint": 3},
                         "476": {"marking": 1, "package": 1}, "483": {"schematic": 1}, "484": {"summary": 2}, "489": {"receiver": 18},
                         "500": {"package": 1}, "502": {"spec": 10}, "508": {"package": 4, "footprint": 1},
                         "517": {"comparison": 14, "legacy": 47}, "518": {"package": 2},
                         "520": {"package": 1}, "528": {"installation": 4}, "531": {"materials": 5},
                         "534": {"package": 6, "family": 438}, "542": {"legacy": 5},
                         "543": {"package": 2, "comparison": 1}, "552": {"package": 1}, "554": {"schematic": 1},
                         "559": {"package": 1, "footprint": 1}, "560": {"package": 6, "footprint": 1},
                         "584": {"AN4077": 9}, "599": {"package": 1},
                         "600": {"package": 1, "footprint": 1}, "613": {"spec": 9},
                         "626": {"footprint": 5, "package": 1},
                         "631": {"footprint": 1, "spec": 6}, "633": {"footprint": 1},
                         "639": {"footprint": 6, "catalogue": 1}, "646": {"marking": 2},
                         "656": {"hardware": 64}, "665": {"guide": 115},
                         "674": {"drawing": 6, "legacy": 9}, "680": {"assembly": 13},
                         "689": {"package": 1, "marking": 2}, "691": {"discontinuation": 1},
                         "695": {"drawing": 1}, "733": {"guide": 4}, "740": {"drawing": 1},
                         "750": {"catalogue": 2, "footprint": 2}, "754": {"shield": 3},
                         "764": {"drawing": 2}, "774": {"drawing": 2},
                         "778": {"drawing": 2, "application": 21}, "779": {"comparison": 3},
                         "780": {"marking": 1, "design": 2}, "781": {"package": 6},
                         "785": {"comparison": 1},
                         "786": {"marking": 6, "packaging": 3, "design": 6},
                         "787": {"plating": 2},
                         "788": {"specification": 10},
                         "792": {"footprint": 4, "mating": 1, "specification": 8},
                         "793": {"legacy": 11},
                         "802": {"modem": 80}, "805": {"comparison": 2},
                         "806": {"legacy": 12, "marking": 6}, "807": {"comparison": 1},
                         "820": {"footprint": 2}, "829": {"application": 25},
                         "854": {"comparison": 47}, "857": {"package": 5, "footprint": 4},
                         "859": {"integration": 72}, "860": {"integration": 64},
                         "867": {"pcn": 5}, "874": {"revision": 43},
                         "875": {"integration": 106}, "884": {"atmel": 14},
                         "894": {"package": 1}, "1008": {"product_sheet": 2}, "1025": {"guide": 21},
                         "1075": {"farnell": 34}, "1093": {"eol": 1}}
            if ref == "1097":
                # The SparkFun host sheet is older than the current JST family PDF.
                host = HERE / "evidence" / ref / "sparkfun.pdf"
                proof = json.loads(host.with_suffix(".json").read_bytes())
                if (proof["heading"] != order or proof["pages"] != 4
                        or proof["source_url"] != "https://cdn.sparkfun.com/assets/1/9/5/1/8/EM406-SMDConnector-eSH.pdf"
                        or sha256(host.read_bytes()).hexdigest() != proof["sha256"]):
                    raise ValueError("Recheck GPS-00579 identification and contact order")
            if ref in auxiliary:
                for stem, pages in auxiliary[ref].items():
                    aux = HERE / "evidence" / ref / (stem + ".pdf")
                    doc = json.loads(aux.with_suffix(".json").read_bytes())
                    expected_heading = {("517", "legacy"): "LSM303DLHTR",
                                        ("542", "legacy"): "BL-M15X881",
                                        ("779", "comparison"): "802-30110-A/B",
                                        ("785", "comparison"): "CS1,CSK-614,621",
                                        ("805", "comparison"): "SBH11-_BPC-D__-ST-BK (11091 Rev J)",
                                        ("807", "comparison"): "UG-2832TSWGG01"}.get((ref, stem), order)
                    if (doc["heading"] != expected_heading or doc["listing"] != p["product_url"]
                            or doc["pages"] != pages or sha256(aux.read_bytes()).hexdigest() != doc["sha256"]):
                        raise ValueError(f"Recheck {stem} drawing for {ref}")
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
            if r["family"] == "axial_resistor":
                from step_recipe import cfr25_bands
                bands = cfr25_bands(p)
                if (r["marking"]["bands"] != bands or mark != " / ".join(bands)
                        or r["marking"]["body_span_mm"] != [1.93, 8.23]
                        or model["expected_bounds_mm"] != [10.76, 2.5, 5.5]):
                    raise ValueError(f"Recheck axial band code and span for {ref}")
            elif mark:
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
            if ref == "804":
                from unittest.mock import patch
                from kicad_agents import display_render_everlight_als_pt19 as sensor
                if key != sensor.PART:
                    raise ValueError("Recheck ALS-PT19 adapter")
                with patch.object(sys, "argv", ["als_pt19", "--check", "--output",
                                                str(ROOT / "tmp/candidates/als_pt19")]):
                    sensor.main()
            elif ref in {"838", "877"}:
                from unittest.mock import patch
                from kicad_agents.required_render_adapter import required_adapter
                name, module = {"838": ("amg8833", "display_render_panasonic_amg8833"),
                                "877": ("bme680", "display_render_bosch_bme680")}[ref]
                sensor = import_module("kicad_agents." + module)
                expected = (module, sha256(Path(sensor.__file__).read_bytes()).hexdigest())
                if key != sensor.PART or required_adapter(r) != expected:
                    raise ValueError(f"Recheck {name} adapter")
                with patch.object(sys, "argv", [name, "--check", "--output",
                                               str(ROOT / "tmp/candidates" / name)]):
                    sensor.main()
            elif ref == "345":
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
    parser.add_argument("--proposed", action="store_true", help="Read selected orders from stdin before registration")
    parser.add_argument("--draft", type=Path, help="Temporary reviewed STEP recipe for proposed orders only")
    args = parser.parse_args()
    if args.draft:
        if not args.proposed:
            parser.error("A draft can only be used with proposed orders")
        from kicad_agents import display_render
        RECIPES = display_render.RECIPES = args.draft
        if any(r["family"] == "radial_aluminum_capacitor" for r in json.loads(args.draft.read_bytes()).values()):
            from kicad_agents import display_render_radial
            display_render_radial.RECIPES = args.draft
    if args.proposed:
        pending = {int(k): v for k, v in json.load(sys.stdin).items()}
        if not args.ranks or set(args.ranks) != set(pending) or not all(pending.values()):
            parser.error("Supply one nonempty order group per selected rank")
        check(args.ranks, pending)
    else:
        check(args.ranks)
