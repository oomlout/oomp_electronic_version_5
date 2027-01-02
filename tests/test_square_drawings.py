"""Check the website squares in isolation. Never run a catalogue build."""
from types import SimpleNamespace
from xml.etree import ElementTree as ET

import pytest
import yaml

from helper.dimension.squares import geometry, pins, prepare, schematic
from kicad_agents import square_action as action
from kicad_agents.web_manifest_action import build_web_manifest
from oomp import alpha_identifiers
from working_action import defer_render_action
import working_oomp
import working_svg


@pytest.fixture
def part():
    key = "electronic_resistor_0603_2_7_ohm"
    return dict(id=key, name=key, taxonomy_1="electronic", taxonomy_2="resistor",
                taxonomy_3="0603", taxonomy_4="2_7_ohm", dimensions_mm=dict(length=1.6, width=.8),
                **alpha_identifiers(key))


def test_permanent_recipe_includes_deferred_build(monkeypatch, part):
    monkeypatch.setenv("_OOMP_DEFER_3D", "1")
    part["regenerate_pngs"] = True
    assert working_oomp.add_square_action(part, 4) == 5
    job = part["oomlout_ai_roboclick_5"]
    assert job["file_test"] == ""
    step, = job["actions"]
    assert step["file_python"] == "kicad_agents/square_action.py"
    assert step["regenerate_pngs"] and not defer_render_action(step)
    assert working_oomp.add_square_action(dict(taxonomy_1="navigation"), 4) == 4


def test_art_identity_and_geometry_holds(part, tmp_path):
    views, gaps = prepare(part, tmp_path, {}, [], None)
    assert set(views) == set(action.VIEWS) and not gaps
    for svg in views.values():
        root = ET.fromstring(svg)
        assert root.attrib["viewBox"] == "0 0 600 600"
        assert svg.count("oom.lt/"+part["md5_6_alpha_upper"]) == 1
        assert "OOMP" not in svg
    assert "1.60 mm" in views["dimensions"] and "Ω" in views["schematic"]
    part["diagram_geometry_unverified"] = True
    held, gaps = prepare(part, tmp_path, {}, [], None)
    assert set(held) == {"schematic"} and set(gaps) == {"dimensions", "pins"}
    part.pop("diagram_geometry_unverified")
    part["dimensions_mm"] = dict(length=10, width=5)
    assert not geometry(part)[0]


def test_cache_legacy_upgrade_repair_and_retirement(part, tmp_path, monkeypatch):
    directory = tmp_path / "parts" / part["id"]
    data = directory/"data"
    data.mkdir(parents=True)
    working = directory/"working.yaml"
    working.write_text(yaml.safe_dump(part), encoding="utf8")
    legacy = data/"working_svg_dimensioned.svg"
    legacy.write_bytes(b"engineering drawing")
    svg, full, thumb = (data/n for n in action.filenames("pins"))
    thumb.write_bytes(b"old thumbnail")
    calls = []

    def fake_export(folder, views):
        calls.append(set(views))
        return {name: value.encode() if name.endswith(".svg") else b"new raster"
                for key, value in views.items() for name in action.filenames(key)}

    monkeypatch.setattr(action, "export", fake_export)
    result = action.build(directory)
    assert len(result["outputs"]) == 9
    assert calls == [set(action.VIEWS)] and thumb.read_bytes() == b"new raster"
    monkeypatch.setattr(working_svg, "__file__", str(tmp_path / "working_svg.py"))
    loaded, = working_svg.get_parts({"part_id": part["id"]}, "project")
    extras = {entry["filename_extra"] for entry in loaded["svg_details"]}
    assert "assembly" in extras and not extras.intersection({"square_pins", "square_schematic"})
    assert action.build(directory) == result and len(calls) == 1
    web = build_web_manifest({"directory": directory})
    assert set(web["square_views"]) == set(action.VIEWS)
    assert web["square_views"]["pins"]["preview"] == "data/"+thumb.name
    full.write_bytes(b"corrupt")
    action.build(directory)
    assert calls[-1] == {"pins"} and full.read_bytes() == b"new raster"
    action.build(directory, force=True)
    assert calls[-1] == set(action.VIEWS)
    part["diagram_geometry_unverified"] = True
    working.write_text(yaml.safe_dump(part), encoding="utf8")
    svg.write_bytes(b"manual change")
    result = action.build(directory)
    assert result["views"] == ["schematic"] and not full.exists() and not thumb.exists()
    assert legacy.read_bytes() == b"engineering drawing" and svg.read_bytes() == b"manual change"
    web = build_web_manifest({"directory": directory})
    assert set(web["square_views"]) == {"schematic"} and svg.name not in str(web["files"])


def test_footprint_order_and_active_low():
    pads = [SimpleNamespace(number=str(i+1), x=x, y=y)
            for i, (x, y) in enumerate([(0,0),(0,1.27),(4,1.27),(4,0)])]
    land = SimpleNamespace(pads=pads, numbers={p.number for p in pads})
    assert pins.dual_rows(land) == 1.27
    pads[2].y = 0
    assert pins.dual_rows(land) is None
    svg = pins.two_rows({"1":"GND","2":"~{RST}","3":"OUT","4":"VCC"}, "")
    assert ">RST<" in svg and "~{" not in svg and "<path" in svg
    assert svg.index(">GND<") < svg.index(">VCC<") < svg.index(">RST<") < svg.index(">OUT<")


def test_legacy_layout_requires_matching_numbers_and_safe_vectors(tmp_path):
    file = tmp_path/"drawing.svg"
    file.write_text('<svg viewBox="0 0 4 2" data-pin-positions="1@0,0|2@1,1">'
                    '<rect width="1" height="1" onclick="bad()"/></svg>')
    assert not schematic.embedded(file, required_pins={"A", "B"})
    safe = schematic.embedded(file, required_pins={"1", "2"})
    assert "<rect" in safe and "onclick" not in safe
    file.write_text('<svg viewBox="0 0 4 2"><image href="other.png"/></svg>')
    assert not schematic.embedded(file)


def test_multi_unit_symbol_uses_all_local_artwork(tmp_path):
    units = [tmp_path/f"unit_{i}.png" for i in (1, 2)]
    for file in units:
        file.with_suffix(".svg").write_text(
            f'<svg viewBox="0 0 10 10"><text>{file.stem}</text></svg>')
    svg = schematic.schematic({"taxonomy_2":"ic"}, {}, None, units, tmp_path)
    assert "unit_1" in svg and "unit_2" in svg
