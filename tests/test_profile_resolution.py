"""Profile gate, engineering hand-off, cache and physical paper checks."""
from copy import deepcopy

import pytest
import yaml

from helper.dimension import profiles, reviewed
from helper.dimension.profiles import chips
from helper.dimension.profiles.model import Profile
from kicad_agents import engineering_action as action
from tools.review_dimension_samples import allowlist, inspect, PILOTS
from tools.check_dimension_proofs import verify_svg


def sample(tag):
    return inspect(tag, allowlist()[tag])[:2]


def test_allowlist():
    table = allowlist()
    assert len(table) == len(set(table.values()))
    assert list(table.values())[:6] == PILOTS
    assert {int(t[:2]) for t in table} == set(range(1, 27))


@pytest.mark.parametrize("tag", ["01a","01b","01c","01d","01e","02a","06a","07b","13c","23c","26b"])
def test_synchronized_projections(tag):
    part, profile = sample(tag)
    views, gaps, _ = action.prepare(part)
    assert "dimensions" not in gaps
    for k in ("dimensions","a4"):
        assert verify_svg(views[k], profile, k == "a4")


@pytest.mark.parametrize("dim", [True, -1, 0, float("nan"), float("inf"), "10"])
def test_bad_dimension(dim):
    with pytest.raises(ValueError):
        Profile("fixture", 10, dim)
    with pytest.raises(ValueError):
        profiles.resolve(dict(taxonomy_2="sensor", dimensions_mm={"length":dim}))


def test_bounds():
    for shape in ("rect","circle","line"):
        p = Profile("fixture", 10, 5)
        getattr(p,shape)(9,4,2,*(() if shape=="circle" else (9,)))
        with pytest.raises(ValueError, match="outside"):
            p.validate()
    with pytest.raises(ValueError, match="inner"):
        Profile("fixture", 10, 5, span=(3, 2, "1")).validate()


def test_block_and_placeholder():
    header,_ = sample("06a")
    block,_ = sample("09a")
    for p in (dict(header, diagram_geometry_unverified=True),
              dict(block, dimensions_mm={"length":10,"width":5}, package_drawing={"body":[34.9,7.4]},
                   connector_dimensions_mm={"positions":10,"pitch":3.5}),
              dict(block, taxonomy_2="display", dimensions_mm={"length":80,"width":36})):
        assert profiles.resolve(p) is None
        assert reviewed.reviewed_dimensions(p) is None
        assert not reviewed.summary_size(p)
        views,gaps,_ = action.prepare(p)
        assert "dimensions" in gaps and not {"dimensions","a4"}.intersection(views)


def test_alternate_fields_only_on_exact_order():
    part,p = sample("03c")
    assert "MAX" in p.labels["height"] and p.height == 1.02
    assert profiles.resolve(dict(part, manufacturer="Other")) is None
    assert profiles.resolve(dict(part, drawing_handoff=None)) is None
    assert profiles.resolve(dict(part, taxonomy_3="1008")) is None
    part["dimensions_mm"]["maximum_height"] = 2
    with pytest.raises(ValueError):
        profiles.resolve(part)


def test_sourced_conflicts_do_not_drop_back_to_envelopes():
    part,_ = sample("07b")
    part["dimensions_mm"]["lead_pitch"] = 25
    jack,_ = sample("21a")
    jack["dimensions_mm"]["axis_height"] = 22
    for p in (part, jack,
              dict(part,manufacturer="Texas Instruments",part_number_manufacturer="TLVH431AQDBZR",
                   dimensions_mm={"length":2.5,"width":3,"height":1.2}),
              dict(sample("12a")[0],taxonomy_2="diode",taxonomy_4="sod_323",manufacturer="Vishay",
                   part_number_manufacturer="BAS16WS-E3-08",
                   drawing_handoff="fixture",dimensions_mm={"maximum_height":1.1})):
        views,gaps,_ = action.prepare(p)
        assert not {"dimensions","a4"}.intersection(views)
        assert "dimensions" in gaps and not reviewed.summary_size(p)


def test_docs_use_mechanical_outline():
    from working_oomp import add_part_page_details
    # The explicit legacy review for 07a is the authoritative input.
    explicit, _ = sample("07a")
    explicit["dimensions_mm"]["lead_pitch"] = 25
    assert reviewed.summary_size(explicit) == "8.55–8.75 × 5.80–6.20 mm"
    part,profile = sample("08a")
    assert part["dimensions_mm"]["length"] != profile.length
    assert reviewed.summary_size(part) == "9.90 × 4.50 mm"
    page = add_part_page_details(deepcopy(part))["part_page"]
    assert "9.90 × 4.50 mm" in page["summary"] and "10.31" not in page["summary"]
    assert {"title":"Outline", "value":"9.90 × 4.50 mm"} in page["quick_facts"]
    page = add_part_page_details(dict(part, diagram_geometry_unverified=True))["part_page"]
    assert "outline of" not in page["summary"]
    assert not any(fact["title"]=="Outline" for fact in page["quick_facts"])
    assert "MAX" in reviewed.summary_size(sample("03c")[0])


def test_action_selection():
    from working_oomp import add_engineering_action
    p,_ = sample("01a")
    assert add_engineering_action(p, 3) == 4
    assert p["oomlout_ai_roboclick_4"]["actions"][0]["file_python"].endswith("engineering_action.py")
    assert add_engineering_action(dict(p, diagram_geometry_unverified=True),3) == 3
    assert add_engineering_action(dict(p, manufacturer="Unknown"),3) == 3
    assert add_engineering_action(dict(p, manufacturer="Unknown",zcode_part_source="fixture"),3) == 4


def test_cache_rechecks_source_and_artwork(monkeypatch, tmp_path):
    p,_ = sample("01a")
    folder = tmp_path/p["id"]
    folder.mkdir()
    (folder/"working.yaml").write_text(yaml.safe_dump(p),encoding="utf8")
    exports = []
    def stub(out, views, *_):
        exports.append(views["dimensions"])
        (out/"dimensions.svg").write_text(views["dimensions"], encoding="utf8")
    monkeypatch.setattr(action, "_export", stub)
    rules = deepcopy(chips.rules())
    monkeypatch.setattr(chips, "rules", lambda: rules)
    first = action.build(folder)
    assert action.build(folder) == first and len(exports)==1
    # A citation change with identical rendered text must refresh provenance.
    rule = chips.series(p)
    rule["source"] += " checked"
    second = action.build(folder)
    assert first["inputs"] != second["inputs"] and exports[0]==exports[1]
    rule["measurements"]["bottom_end"]["nom"] = .32
    third = action.build(folder)
    assert second["inputs"] != third["inputs"] and exports[1]!=exports[2]
    target = folder/"data/drawings/dimensions.svg"
    target.write_text("truncated",encoding="utf8")
    assert action.build(folder)==third and len(exports)==4
    assert target.read_text(encoding="utf8")==exports[2]
