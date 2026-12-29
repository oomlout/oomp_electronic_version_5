"""Safeguards for the board-derived references and the five researched ranks."""
from math import dist

import pytest
import yaml

from kicad_agents.ranked_intake import load_jobs, ROOT, brief
from kicad_agents.ranked_references import STATUS, mappings, check_assignment, reference_fields
from kicad_agents.ranked_reference_models import SPECS
from kicad_agents.kicad_library_agent import Masters, sx
from kicad_agents.review_sam_m8q import compare


@pytest.fixture(scope="module")
def jobs():
    return {n: job for name in ("301_600", "601_1100")
            for n, job in load_jobs(ROOT / "queue" / name).items()}


def batch(n):
    return ROOT / "queue" / ("301_600" if n < 601 else "601_1100")


def test_assignment_rejects_missing_duplicate_and_unknown():
    component = {"rank": 1, "where_used": {"a": ["J1", "J2"], "b": ["J1"]}}
    check_assignment(component, {"electronic_a": ["J1", "J2"]})
    for refs in (["J1"], ["J2", "J1", "J1"], ["J1", "J3"]):
        with pytest.raises(ValueError):
            check_assignment(component, {"electronic_a": refs})


def test_ledger_and_board_definitions(jobs):
    for rank in SPECS:
        c, row, sites = jobs[rank]
        if row["status"] == "scene prepared":  # later replacement with a verified order
            continue
        parts = mappings(batch(rank))[str(rank)]
        expected = reference_fields(ROOT, c, parts)
        assert all(row[k] == v for k, v in expected.items())
        assert row["status"] == STATUS and not row["order"] and not row["footprint"]
        assert brief(jobs[rank], batch(rank))["board_parts"] == parts
        assert "Hold assembly" in row["assembly"]
        assert all(a["board_hash"] == "match" for a, _ in sites)


def test_flex_tail_pitch_and_terminal_count(jobs):
    for rank, count, pitch in ((360, 24, .5), (365, 24, .5), (374, 24, .5), (382, 24, .5),
                               (388, 14, .8), (682, 40, .5), (713, 37, 1)):
        for _, e in jobs[rank][2]:
            p = {int(num): ((pos["x"], pos["y"]), net)
                 for num, _, net, _, pos, *_ in e["pads"] if num.isdigit()}
            assert set(p) == set(range(1, count+1))
            for i in range(1, count):
                assert dist(p[i][0], p[i+1][0]) == pytest.approx(pitch)
            if rank in (365, 374, 382):
                assert p[4][1]  # panel requiring open pin 4 is unsafe here


def test_snaps_and_gpio(jobs):
    def signals(n):
        return {site["reference"]: e["pads"][0][2] for site, e in jobs[n][2]}
    assert signals(659) == signals(660)
    assert set(signals(659)) == {f"JP{i}" for i in range(3, 14)}
    assert len(jobs[797][1]["order"].split(" | ")) == 2
    nets = {p[0]: p[2] for p in jobs[797][2][0][1]["pads"]}
    for n in range(1, 41):
        assert nets[str(n)] == nets[f"{n}B"]


def test_led_colours_and_drill(jobs):
    row = jobs[734][1]
    if row["status"] != STATUS:
        pytest.skip("Replaced by reviewed order")
    lookup = mappings(batch(734))["734"]
    records = {key: yaml.safe_load((ROOT/path).read_bytes()) for key, path in
               zip(lookup, row["definition"].split(" | "), strict=True)}
    assert {refs[0]: records[k]["electrical"]["colour"] for k, refs in lookup.items()} == {
        "D2": "yellow", "D3": "green", "D4": "red", "D5": "blue"}
    for _, e in jobs[734][2]:
        assert [(p[0], p[4]["x"], p[5]) for p in e["pads"]] == [("1", 1.27, .6), ("2", -1.27, .6)]


def test_no_automatic_crystal_substitution(jobs):
    row = jobs[380][1]
    if row["order"] == "CM4012M00010001":
        assert "100 Ω" in row["board_review"] and "50 Ω" in row["board_review"]
        assert "No substitution" in row["assembly"]
    assert jobs[791][1]["marking"] == "Dd"


def test_installed_sam_pattern(jobs):
    path = Masters().footprint_path("RF_GPS:ublox_SAM-M8Q")
    doc = sx.parse(path.read_text(encoding="utf8"))
    assert compare(doc, jobs[853][2][0][1]) == pytest.approx(8.45)
    next(p for p in sx.children(doc, "pad") if p[1] == "1")[1] = "20"
    with pytest.raises(ValueError):
        compare(doc, jobs[853][2][0][1])
