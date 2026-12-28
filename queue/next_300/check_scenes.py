"""Run with tmp/intake_render_env/Scripts/python.exe. Never create images."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from kicad_agents.display_render import generate, RECIPES
from kicad_agents import display_render_mlt_7525
from kicad_agents import display_render_artemis_wrl_15484
from kicad_agents import display_render_abracon_abm3b_12_000
from kicad_agents import display_render_abracon_abm3b_12_288
from kicad_agents import display_render_abracon_abm3b_16_000
from kicad_agents import display_render_te_2199230_4
from kicad_agents import display_render_ws2812b_2020_v6
from kicad_agents import display_render_xunpu_fpc_05f_18ph20
from kicad_agents import display_render_nr4018t100m
from kicad_agents import display_render_mpl2520s100mwt
from kicad_agents import display_render_amphenol_10103594
from kicad_agents import display_render_re1c002untcl
from kicad_agents import (display_render_ftsh_105_01_l_d, display_render_mhpa2121urgbdt,
                          display_render_wurth_65100516121, display_render_cstce16m0v53)

DRAWINGS = {1: display_render_ftsh_105_01_l_d, 2: display_render_mhpa2121urgbdt,
            26: display_render_mlt_7525,
            25: display_render_artemis_wrl_15484,
            47: display_render_abracon_abm3b_12_000,
            39: display_render_abracon_abm3b_12_288,
            22: display_render_abracon_abm3b_16_000,
            20: display_render_te_2199230_4,
            16: display_render_ws2812b_2020_v6,
            14: display_render_xunpu_fpc_05f_18ph20,
            12: display_render_nr4018t100m,
            10: display_render_mpl2520s100mwt,
            8: display_render_amphenol_10103594,
            9: display_render_re1c002untcl,
            3: display_render_wurth_65100516121, 5: display_render_cstce16m0v53}

PARTS = {
    1: ("FTSH-105-01-L-D", "", 1),
    2: ("MHPA2121URGBDT", "", 2),
    3: ("65100516121", "", 1),
    4: ("BZT52C3V6S-7-F", "W4", 2),
    5: ("CSTCE16M0V53-R0", "", 7),
    6: ("CSTCE8M00G52-R0", "80", 1),
    8: ("10103594-0001LF", "", 1),
    9: ("RE1C002UNTCL", "QR", 1),
    10: ("MPL2520S100MWT", "", 1),
    11: ("MIC5219-3.3YM5-TR", "LG33", 2),
    12: ("NR4018T100M", "", 3),
    14: ("FPC-05F-18PH20", "", 1),
    15: ("9774025151R", "", 1),
    16: ("WS2812B-2020-V6", "", 2),
    17: ("PESD1CAN,215", "AN", 2),
    18: ("EEEFK1E470P", "47\nE FK.", 47),
    19: ("WS2812", "", 2),
    20: ("2199230-4", "E", 1),
    21: ("W25Q128JVPIM", "25Q128JVPM", 100),
    22: ("ABM3B-16.000MHZ-B2-T", "16.000", 2),
    23: ("CSTCE12M0G52-R0", "Z0", 1),
    24: ("DRV5053VAQDBZR", "1M42", 18),
    25: ("WRL-15484", "SparkFun Electronics\nFCC ID: 2ASW8-ART3MIS\nIC: 25186-ART3MIS\nModel: ArtemisV1", 4),
    26: ("MLT-7525", "", 4),
    39: ("ABM3B-12.288MHZ-B2-T", "12.288", 2),
    47: ("ABM3B-12.000MHZ-B2-T", "12.000", 2),
    139: ("MCP23017-E/SS", "MCP23017\nE/SS", 26),
    201: ("SPX3819M5-L-5-0", "M3", 4),
    234: ("SPX3819M5-L-1-2/TR", "A4", 4),
    235: ("SPX3819M5-L-1-8/TR", "G3", 4),
}


def check(selected=None):
    recipes = json.loads(RECIPES.read_bytes())
    for rank in selected or PARTS:
        order, mark, page = PARTS[rank]
        key, = [k for k, r in recipes.items() if r.get("represented_mpn") == order]
        r = recipes[key]
        if rank == 11 and (r["marking"].get("underline_prefix") != 2
                           or r["marking"].get("rotation_degrees") != 90):
            raise ValueError("Check the MIC5219 lead-free LG prefix and pin 1 orientation")
        evidence = r["marking"]["evidence"]
        source = ROOT / "config/zcode_part_details" / key
        if (r["marking"]["text"] != mark or evidence.get("page") != page
                or ROOT / evidence["file"] != source / "datsheet.pdf"
                or ROOT / evidence["source_record"] != source / "working.yaml"
                or not (source / "working.yaml").is_file()):
            raise ValueError(f"Rank {rank} has inconsistent marking evidence")
        part = yaml.safe_load((source / "working.yaml").read_bytes())
        document = (source / "datsheet.pdf").read_bytes()
        if hashlib.sha256(document).hexdigest() != evidence["sha256"]:
            raise ValueError(f"Rank {rank} datasheet content changed")
        if part["part_number_manufacturer"] != order or part["manufacturer"] != r["represented_manufacturer"]:
            raise ValueError(f"Rank {rank} order or manufacturer differs")
        folder = HERE / "evidence" / f"{rank:03}"
        if folder.exists():
            meta = json.loads((folder / "datasheet.json").read_bytes())
            if (meta.get("document_order", meta["heading"]) != order or meta["listing"] != part["product_url"]
                    or meta["source_url"] != part["datasheet_url"] or meta["sha256"] != evidence["sha256"]):
                raise ValueError(f"Rank {rank} provenance mismatch")
        if rank == 14:
            original = (folder / "original.pdf").read_bytes()
            pointer = b"/Prev 299779"
            if (hashlib.sha256(original).hexdigest() != meta["original_sha256"]
                    or original.count(pointer) != 1
                    or original.replace(pointer, b"/Prev 297847") != document):
                raise ValueError("Unexpected change to the FPC drawing or its index repair")
        if rank == 1:
            layout = json.loads((folder / "pcb.json").read_bytes())
            if hashlib.sha256((folder / "pcb.pdf").read_bytes()).hexdigest() != layout["sha256"]:
                raise ValueError("Samtec board drawing changed")
        if "photograph" in evidence:
            photo = json.loads((folder / "photograph.json").read_bytes())
            if photo != evidence["photograph"] or not photo["observed"].startswith(mark):
                raise ValueError(f"Rank {rank} sample photograph differs")
        if rank in DRAWINGS:
            adapter = DRAWINGS[rank]
            if adapter.PART != key:
                raise ValueError(f"Wrong part adapter for rank {rank}")
            adapter.studio.run(adapter.model, adapter.__file__)
        else:
            generate(key, check=True, force=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ranks", type=int, nargs="*")
    check(parser.parse_args().ranks)
