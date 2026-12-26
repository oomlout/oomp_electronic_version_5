"""Checks for the purchasing and usage decisions behind the priority review."""
import hashlib
import json
from decimal import Decimal
from pathlib import Path
import re
from types import SimpleNamespace

import pytest
import yaml

from action_prioritise_parts import placements
from kicad_agents.oomp_matching_agent import match_component
from working_oomp_populate_reviewed import frc_documentation
from working_oomp_populate_lcsc_research_data import LCSC_RESEARCH
from working_oomp_populate_connector_jst_cable_data import PARTS, PDF_OWNERS
from shared_datasheets import reviewed_sheet
from kicad_agents.placement_review import BAT54W, BEAD, CAPACITOR, FUSE

ROOT = Path(__file__).resolve().parents[1]
REVIEWS = json.loads((ROOT / "config/component_reviews.json").read_bytes())


@pytest.mark.parametrize("key", [k for k, r in REVIEWS.items()
                                 if r.get("series") == "FOJAN FRC"])
def test_frc_code_matches_value_and_listing(key):
    assert REVIEWS[key]["match"]["manufacturer"] == "FOJAN"
    part = yaml.safe_load((ROOT / "parts_source" / key / "working.yaml").read_bytes())
    mpn = part["part_number_manufacturer"]
    code = re.fullmatch(r"FRC(0201|0402|0603|0805|1206)(F|J)([0-9R]+) ?TS", mpn)
    size, grade, digits = code.groups()
    resistance = (Decimal(digits.replace("R", ".")) if "R" in digits
                  else Decimal(digits[:-1]) * 10 ** int(digits[-1]))
    assert key == f"electronic_resistor_{size}_{resistance.normalize():f}_ohm"
    spec = part["electrical"]
    assert spec["tolerance"] == {"F": "±1%", "J": "±5%"}[grade]
    assert spec["power_rating"] == {"0201": "50 mW", "0402": "62.5 mW", "0603": "100 mW",
                                    "0805": "125 mW", "1206": "250 mW"}[size]
    listing = next(row["product_name"] for row in part["part_numbers_lcsc"]
                   if row["part_number"] == part["part_number_lcsc"])
    for field in ("resistance", "tolerance", "power_rating"):
        assert spec[field].replace(" ", "") in listing.replace(" ", "")
    number, scale = re.fullmatch(r"([0-9.]+)([kM]?)Ω", spec["resistance"]).groups()
    assert Decimal(number) * {"": 1, "k": 1000, "M": 1000000}[scale] == resistance
    assert size in listing
    for field, expected in frc_documentation(part).items():
        assert part[field] == expected
    assert part["datasheet_url"] in (ROOT / "parts" / key / "README.md").read_text("utf8")


@pytest.mark.parametrize("key, value, disposition, group", [
    (BEAD, "Ferrite", "unverified", "0603 bead"),
    (BEAD, "30Ω/1.8A", "conflict", "30 Ω"),
    (BEAD, "Ferrite 2.5k", "conflict", "2500 Ω"),
    (BEAD, "600Ω 1A", "conflict", "1000 mA"),
    (BEAD, "600Ω 500mA", None, None),
    (FUSE, "250mA PTC Fuse", "family", "250 mA"),
    (FUSE, "6V+ 500mA", "family", "500 mA"),
    (FUSE, "Polyfuse", "family", "unspecified"),
    (BAT54W, "PMEG4005EJ", "conflict", "PMEG4005EJ"),
    (BAT54W, "BAT60A", "conflict", "BAT60A"),
    (BAT54W, "BAT54W", None, None),
    (CAPACITOR, "10uF 16V X5R", "conflict", "16 V"),
    (CAPACITOR, "10uF, 6.3V", None, None),
])
def test_matching_and_usage_agree_even_with_override(key, value, disposition, group):
    component = dict(reference="X1", pcb=dict(value=value), oomp=dict(status="matched", oomp_id=key))
    index = SimpleNamespace(by_id={key: {}})
    result = match_component(index, component, overrides={"X1": key})
    reviews = {}
    found = placements({"components": [component]}, reviews, "project")
    accepted = disposition in (None, "family")
    assert result["accepted"] == accepted == (key in found)
    assert result["oomp_id"] == (key if accepted else None)
    if disposition:
        row, = reviews.values()
        assert (row["disposition"], row["requirement"]) == (disposition, group)
    else:
        assert not reviews


@pytest.mark.parametrize("mpn", ["DT1042-04SO", "1776275-2"])
def test_archived_documents(mpn):
    key, = (k for k, r in REVIEWS.items() if r["match"].get("part_number_manufacturer") == mpn)
    folder = ROOT / "parts_source" / key
    record = yaml.safe_load((folder / "datasheet_source.yaml").read_bytes())
    pdf = (folder / "datasheet.pdf").read_bytes()
    assert pdf.startswith(b"%PDF-") and hashlib.sha256(pdf).hexdigest() == record["sha256"]
    assert pdf == (ROOT / "parts" / key / "data/datasheet.pdf").read_bytes()


@pytest.mark.parametrize("mpn, code, orientation", [
    ("SM02B-SRSS-TB", "C160402", "Right Angle"),
    ("SM03B-SRSS-TB", "C160403", "Right Angle"),
    ("BM03B-SRSS-TB", "C160389", "Vertical"),
])
def test_jst_sh_model_pitch_and_orientation(mpn, code, orientation):
    key, = (k for k, r in REVIEWS.items() if r["match"].get("part_number_manufacturer") == mpn)
    research = LCSC_RESEARCH[key]
    assert research["supplier_mpn"] == mpn + "(LF)(SN)"
    assert research["part_number_lcsc"] == code
    assert f"{int(mpn[2:4])} position 1mm Pitch" in research["lcsc_description"]
    assert orientation in research["lcsc_description"]
    part = yaml.safe_load((ROOT / "parts_source" / key / "working.yaml").read_bytes())
    assert part.get("lcsc_research_status") != "rejected"
    assert any(d["key"] == "lcsc" and d["part_number"] == code for d in part["distributors"])


@pytest.mark.parametrize("mpn, names", [
    ("DT1042-04SO", "IO1 VN IO2 IO3 VP IO4"),
    ("AD8495ARMZ", "-IN REF -Vs NC SENSE OUT +Vs +IN"),
])
def test_schematic_pin_labels(mpn, names):
    key, = (k for k, r in REVIEWS.items()
            if r["fields"].get("part_number_manufacturer", r["match"].get("part_number_manufacturer")) == mpn)
    svg = ROOT / "parts" / key / "data/working_svg_schematic_pins.svg"
    labels = re.findall(r">([^<>\n]+)<", svg.read_text(encoding="utf8"))
    assert labels == [s for n, name in enumerate(names.split(), 1) for s in (str(n), name)]


def test_jst_cable_references_have_one_direct_owner_per_series():
    for row in PARTS:
        key = row["id"]
        owner = PDF_OWNERS[row["family"]]
        part = yaml.load((ROOT / "parts_source" / key / "working.yaml").read_bytes(),
                         Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        assert part.get("oomp_datasheet_common_with", key) == owner
        sheet = reviewed_sheet(key, part)
        assert sheet == {"path": f"../../parts_source/{owner}/datasheet.pdf", "page": row["pdf_page"]}
        page = (ROOT / "parts" / key / "README.md").read_text(encoding="utf8")
        assert f"]({sheet['path']})" in page and f"PDF page {row['pdf_page']}" in page
        assert not any(asset["file_destination"] == "datasheet.pdf" for asset in part["file_copy"])
