"""Check intake evidence and keep unresolved package studies out of the catalogue."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "queue/next_300"
GUIDE = json.loads((HERE / "oomp_next_300_full.json").read_bytes())


def sites(rank):
    for board, refs in GUIDE["components"][rank-1]["where_used"].items():
        for ref in refs:
            yield GUIDE["evidence"][board]["references"][ref]


def test_orders_link_to_their_own_evidence():
    recipes = json.loads((ROOT / "source_file/display_render/recipes.json").read_bytes())
    with (HERE / "progress.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert [int(r["rank"]) for r in rows] == list(range(1, 301))
    assert rows[0]["order"] == "FTSH-105-01-L-D"
    assert "0.508" in rows[0]["board_review"] and "0.71" in rows[0]["assembly"]
    seen = set()
    for rank, row in enumerate(rows, 1):
        assert int(row["placements"]) == len(list(sites(rank)))
        if row["status"] == "research":
            assert not any(row[k] for k in ("order", "definition", "catalogue_id", "marking"))
            assert (HERE / "evidence" / f"{rank:03}" / "README.md").is_file()
            continue
        assert row["status"] == "scene prepared"
        for key, order, definition, sha, policy in zip(
                *(row[k].split(" | ") for k in ("catalogue_id", "order", "definition", "sha256", "policy")),
                strict=True):
            assert order not in seen
            seen.add(order)
            assert recipes[key]["represented_mpn"] == order
            assert recipes[key]["marking"]["policy"] == policy
            source = ROOT / definition
            assert source.parent.name == key and source.is_file()
            pdf = source.with_name("datasheet.pdf" if rank == 44 else "datsheet.pdf")
            assert hashlib.sha256(pdf.read_bytes()).hexdigest() == sha


def test_scaled_studio_envelopes():
    with (HERE / "progress.csv").open(encoding="utf8") as f:
        dims = {int(r["rank"]): r["scene_xyz_mm"] for r in csv.DictReader(f)}
    # Includes contacts and any below-board projections. Values in mm.
    assert dims[3] == "9.600 x 9.250 x 4.900"
    assert dims[55] == "2.400 x 3.000 x 1.000"
    assert dims[56] == "2.700 x 2.900 x 1.025"
    assert dims[147] == "2.800 x 2.900 x 1.250"
    assert len(dims[82].split(" | ")) == 2
    assert dims[7] == "12.550 x 5.500 x 6.500"
    assert dims[206] == "7.800 x 7.200 x 2.100"


def test_approved_samtec_does_not_cover_the_smt_header():
    assert len(list(sites(1))) == 50
    for site in sites(1):
        assert len(site["pads"]) == 10
        assert all(p[1] == "thru_hole" and p[5] == .508 for p in site["pads"])
    with (HERE / "progress.csv").open(encoding="utf8") as f:
        row = next(r for r in csv.DictReader(f) if int(r["rank"]) == 7)
    assert row["order"] == "KLS1-202CE-10-T3-B-R"
    assert row["catalogue_id"] == "electronic_connector_header_1_27_mm_pitch_surface_mount_dual_row_10_pin_shrouded_with_posts_kls_kls1_202ce_10_t3_b_r"
    assert "HOLD ASSEMBLY" in row["assembly"]
    key_nets = Counter(next(p[2] for p in s["pads"] if p[0] == "7") for s in sites(7))
    assert key_nets == {None: 10, "GND": 9, "N$4": 1}
    assert len(list(sites(7))) == 20
    for site in sites(7):
        assert [p[1] for p in site["pin_names"]] == "VCC SWDIO GND SWDCLK GND SWO KEY TDI GNDDETECT NRESET".split()
        pads = site["pads"]
        assert [(p[4]["x"], p[4]["y"], p[5]) for p in pads if p[1] == "np_thru_hole"] == [
            (-1.905, 0., 1.), (1.905, 0., 1.)]
        contacts = [p for p in pads if p[1] == "smd"]
        assert len(contacts) == 10
        for i, pad in enumerate(contacts):
            assert pad[0] == str(i+1)
            assert (pad[4]["x"], pad[4]["y"]) == ((i//2 - 2)*1.27, -2.15 if i % 2 else 2.15)
            assert (pad[3]["x"], pad[3]["y"]) == (.76, 2.6)


@pytest.mark.parametrize("rank, pitch, names", [
    (97, .6604, "SDA SCL ATEST0 GND0 SB3V GPIO6 NC1 TESTTI TESTBI VCC1 GND1 NBO0 NBO1 NBO2 "
                "ATEST1 RST ATEST2 GND VCC2 ATEST3 CLK ATEST4 ATEST5 VCC3 GND3 ATEST6 ATEST7 ATEST8"),
    (206, .65, "P03 P04 P05 P06 P07 VCC SPK_P SPK_N NC PAD_EQO PAD_EQI GND VPP VDD "
               "OSCI/P10 OSCO/P11 RESET P00 P01 P02"),
])
def test_bare_chip_studies_follow_board_pin_names_and_pitch(rank, pitch, names):
    assert len(list(sites(rank))) == (2 if rank == 97 else 1)
    with (HERE / "progress.csv").open(encoding="utf8") as f:
        row = next(r for r in csv.DictReader(f) if int(r["rank"]) == rank)
    part = yaml.safe_load((ROOT / row["definition"]).read_bytes())
    symbol = yaml.safe_load((ROOT / "config/kicad_custom" / (row["catalogue_id"] + ".yaml")).read_bytes())
    pins = part["pins"]
    assert [pins[f"pin_{i}"]["name"] for i in range(1, len(pins)+1)] == names.split()
    ground = 4 if rank == 97 else 12
    assert pins[f"pin_{ground}"]["type"] == "power_in"
    assert all(site["pads"][ground-1][2] == "GND" for site in sites(rank))
    assert "HOLD ASSEMBLY" in row["assembly"]
    if rank == 206:
        assert row["order"] == row["marking"] == "WTV020SD-20SS"
        assert row["policy"] == "illustrative_literal"
        assert row["footprint"] == "Package_SO:SSOP-20_5.3x7.2mm_P0.65mm"
        assert "1.27 mm SOP" in part["datasheet_note"]
    for side in ("left", "right"):
        for number, name, kind in symbol["symbol"][side]:
            pin = pins[f"pin_{number}"]
            assert (pin["name"], pin["type"]) == (name, kind)
    for site in sites(rank):
        assert dict(site["pin_names"]) == {str(i): name for i, name in enumerate(names.split(), 1)}
        pads = site["pads"]
        assert len(pads) == len(names.split())
        assert all(p[1] == "smd" and p[0] == str(i) for i, p in enumerate(pads, 1))
        mid = len(pads)//2
        for row in (pads[:mid], pads[mid:][::-1]):
            for a, b in zip(row, row[1:]):
                assert b[4]["y"] - a[4]["y"] == pytest.approx(pitch)
