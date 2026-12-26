"""The evidence in the review registry must match what a reader can see."""
import hashlib
import json
import re
from pathlib import Path

import pytest
import yaml

from action_audit_parts import audit
from kicad_agents.kicad_sexpr import child, children, parse, value
from shared_datasheets import reviewed_sheet
from working_oomp_populate_reviewed import CH340C, apply_reviews

ROOT = Path(__file__).resolve().parents[1]
REVIEWS = json.loads((ROOT / "config/component_reviews.json").read_bytes())
TSSOP_PINS = {
    "74VHC04MTCX": "A0 O0 A1 O1 A2 O2 GND O3 A3 O4 A4 O5 A5 VCC",
    "74LCX14MTCX": "I0 O0 I1 O1 I2 O2 GND O3 I3 O4 I4 O5 I5 VCC",
    "74VHC14MTCX": "A1 O1 A2 O2 A3 O3 GND O4 A4 O5 A5 O6 A6 VCC",
    "74VHC32MTCX": "A0 B0 O0 A1 B1 O1 GND O2 B2 A2 O3 B3 A3 VCC",
    "74VHC125MTCX": "OE0# B0 O0 OE1# B1 O1 GND O2 B2 OE2# O3 B3 OE3# VCC",
    "AD8694ARUZ-REEL": "OUT_A -IN_A +IN_A V+ +IN_B -IN_B OUT_B OUT_C -IN_C +IN_C V- +IN_D -IN_D OUT_D",
}


def record(folder):
    return yaml.load((folder / "working.yaml").read_bytes(),
                     Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


@pytest.mark.parametrize("key", REVIEWS)
def test_review_publication(key):
    source = record(ROOT / "parts_source" / key)
    folder = ROOT / "parts" / key
    generated = record(folder)
    page = (folder / "README.md").read_text(encoding="utf-8")
    review = REVIEWS[key]
    assert review["match"]
    for field, expected in {**review["match"], **review["fields"]}.items():
        assert source[field] == generated[field] == expected
    for field, expected in review.get("selection", {}).items():
        assert source["jlcpcb_selection"][field] == generated["jlcpcb_selection"][field] == expected
    if "electrical_note" in source:
        assert "## Electrical specifications" in page
    if "package_warning" in source:
        assert "Package review required" in page
        assert source["package_warning"] in record_web_summary(folder)
    if "Archived [LCSC" in source.get("electrical_note", ""):
        listing = next(row["product_name"] for row in source["part_numbers_lcsc"]
                       if row["part_number"] == source["part_number_lcsc"])
        for item in source["electrical"].values():
            assert item.replace(" ohms", "Ω") in listing
        if "_quarter_watt_" in key:
            assert "250mW" in listing
    if "datasheet_warning" in source:
        result = audit(folder)
        assert not result.checks["pdf"]
        assert "(data/datasheet.pdf)" not in page
        web = yaml.safe_load((folder / "web.yaml").read_bytes())
        assert not any(item["path"] == "data/datasheet.pdf" for item in web["files"])
        assert result.checks["link"] == bool(source.get("datasheet_url"))
        if source.get("datasheet_url"):
            assert f"[Correct online datasheet]({source['datasheet_url']})" in page
        assert source["datasheet_warning"] in page
    if "owner" in review or "published_datasheet_owner" in source or "source_datasheet_page" in generated["part_page"]:
        checked = reviewed_sheet(key, source)
        assert f"]({checked['path']})" in page
        assert f"PDF page {checked['page']}" in page
        assert not reviewed_sheet(key, dict(source, part_number_manufacturer="changed"))


def record_web_summary(folder):
    return yaml.safe_load((folder / "web.yaml").read_bytes())["summary"]


@pytest.mark.parametrize("key", [k for k, r in REVIEWS.items() if r.get("series", "").startswith("JST ")])
def test_jst_header_footprint_and_sheet(key):
    family = REVIEWS[key]["series"].split()[1]
    pitch, digest = {
        "PH": (2, "447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96"),
        "SH": (1, "ea3071ca5ee5a6069eba534fa39a10f34c9fb742ee42135a69ab4156bfa0f5de"),
        "XH": (2.5, "9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90"),
    }[family]
    root = ROOT / "parts" / key
    part = record(root)
    mpn = part["part_number_manufacturer"]
    count = int(re.search(r"(\d+)B-", mpn)[1])
    assert ("right_angle" in key) == mpn.startswith("S")
    assert ("surface_mount" in key) == mpn.endswith("-TB")
    assert len(part["pins"]) == count
    assert "header_dimensions_mm" not in part
    assert "C3012223" not in str(part["dimension_reference"])
    assert part["product_url"] in (root / "README.md").read_text("utf8")
    assert hashlib.sha256((root / "data/datasheet.pdf").read_bytes()).hexdigest() == digest
    mod = parse(next((root / "data/kicad").rglob("*.kicad_mod")).read_text("utf8"))
    pads = sorted((int(p[1]), float(child(p, "at")[1])) for p in children(mod, "pad")
                  if str(p[1]).isdigit())
    assert [n for n, x in pads] == list(range(1, count + 1))
    for n, x in pads:
        assert abs(x - pads[0][1]) == pytest.approx((n - 1) * pitch)


def test_changed_supplier_cannot_inherit_an_old_rating():
    key = "electronic_resistor_0402_390_ohm"
    part = dict(REVIEWS[key]["match"], part_number_lcsc="C999999")
    apply_reviews({key: part})
    assert "electrical" not in part
    assert "published_datasheet_owner" not in part


@pytest.mark.parametrize("key", [CH340C] + [k for k, r in REVIEWS.items() if "pins" in r["fields"]])
def test_additional_terminal_maps(key):
    folder = ROOT / "parts" / key
    generated = record(folder)
    pins = {v["number"]: v for v in generated["pins"].values()}
    directory = folder / "data/kicad"
    symbol = child(parse((directory / f"{key}.kicad_sym").read_text(encoding="utf-8")), "symbol")
    names = {value(pin, "number"): value(pin, "name") for unit in children(symbol, "symbol")
             for pin in children(unit, "pin")}
    assert pins.keys() == names.keys()
    if key == CH340C:
        assert names["8"] == "NC" and pins["8"]["name"] == "OUT#"
        assert "pin 8" in generated["pin_note"]
    elif key.endswith("_ad8495armz"):
        assert names["6"] in ("", "~")
        assert {n: p["name"] for n, p in pins.items()} == {**names, "6": "OUT"}
    elif generated.get("part_number_manufacturer") in TSSOP_PINS:
        # Generic logic symbols often omit gate names. Verify all electrical
        # types and preserve the polarity and supply names they do expose.
        expected = TSSOP_PINS[generated["part_number_manufacturer"]].split()
        assert [pins[str(n)]["name"] for n in range(1, 15)] == expected
        for unit in children(symbol, "symbol"):
            for pin in children(unit, "pin"):
                p = pins[value(pin, "number")]
                assert p["type"] == str(pin[1])
                label = value(pin, "name")
                if label in ("+", "-"):
                    assert p["name"].startswith(label + "IN")
                elif label:
                    assert label == p["name"]
    else:
        assert {n: p["name"] for n, p in pins.items()} == names
    for asset in json.loads((directory / "manifest.json").read_bytes())["assets"]:
        if asset["kind"] in ("machine_solder", "hand_solder"):
            footprint = parse((directory / asset["file"]).read_text(encoding="utf-8"))
            pads = children(footprint, "pad")
            assert {str(pad[1]) for pad in pads if pad[1]} == pins.keys()


@pytest.mark.parametrize("value", ["0_2", "13_3"])
def test_wrong_decade_listings_rejected(value):
    part = record(ROOT / "parts" / f"electronic_resistor_2512_{value}_ohm")
    assert part["lcsc_research_status"] == "rejected"
    assert not part["distributors"] and not part.get("product_url")
