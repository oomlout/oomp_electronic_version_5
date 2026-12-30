import csv
from io import StringIO
import json
import xml.etree.ElementTree as ET

import pytest
import yaml

from helper.dimension.land_pattern import LandPattern
from kicad_agents import engineering_action as action
from kicad_agents.drawing_audit import audit
import working_oomp


LAND = """(footprint "example" (layer "F.Cu")
  (fp_arc (start -2 0) (mid 0 -2) (end 2 0) (layer "F.Fab"))
  (fp_rect (start -20 -20) (end 20 20) (layer "F.CrtYd"))
  (pad "1" smd rect (at 1 2 90) (size 4 2) (layers "F.Cu"))
  (pad "1" smd roundrect (at 2 3) (size 1 1) (roundrect_rratio 0.2) (layers "F.Cu"))
  (pad "" np_thru_hole oval (at 0 0) (size 2 1) (drill oval 2 1) (layers "*.Cu")))"""


@pytest.fixture
def part():
    return dict(id="electronic_example", taxonomy_2="connector", zcode_part_source="source/working.yaml",
                dimensions_mm={"length": 6, "width": 4, "height": 2},
                pins={"pin_1": {"name": "S & D", "number": "1"}})


def test_recipe_keeps_classic_drawings_and_runs_after_cad(part):
    part.update(kicad={"machine_solder": "Example:X"}, diagram_evidence="reviewed", svg_details={"x": 1})
    count = working_oomp.add_part_build_actions(part, 0)
    count = working_oomp.add_engineering_action(part, count)
    scripts = [part[f"oomlout_ai_roboclick_{n}"]["actions"][0]["file_python"]
               for n in range(1, count+1)]
    assert scripts == ["kicad_agents/" + name + ".py" for name in
                       ("zcode_part_assets", "component_svg_action", "kicad_render_action", "engineering_action")]
    assert working_oomp.add_engineering_action({}, 3) == 3


def test_rotated_land_keeps_repeated_contacts_and_slot():
    land = LandPattern(LAND)
    assert land.width == pytest.approx(4.5)
    assert land.height == pytest.approx(6, abs=0.001)
    assert land.numbers == {"1"}
    rows = list(csv.DictReader(StringIO(land.coordinates())))
    assert [r["pad"] for r in rows] == ["1", "1", ""]
    assert [float(rows[0][key]) for key in ("x_right_mm", "y_down_mm", "kicad_angle_deg")] == [1, 2, 90]
    assert rows[2]["drill_height_mm"] == "1.0"


def test_custom_pad_and_rotated_bounds(part):
    land = LandPattern("""(footprint "Example"
        (pad "1" smd custom (at 0 0 90) (size 1 1) (layers "F.Cu")
         (options (anchor rect)) (primitives
          (gr_rect (start 0 -1) (end 2 1) (width 0) (fill yes))
          (gr_circle (center 3 0) (end 4 0) (width 0.2) (fill no)))))""")
    assert land.width == pytest.approx(2.2)
    assert land.height == pytest.approx(4.6)
    svg = action.draw.placement(part, land, True)
    ET.fromstring(svg)
    assert 'rotate(-90)' in svg and 'stroke-linejoin="round"' in svg


def test_cut_and_rounded_corners(part):
    land = LandPattern("""(footprint "Example"
        (pad "1" smd roundrect (at 0 0) (size 1 1) (layers "F.Cu")
          (roundrect_rratio 0.25) (chamfer_ratio 0.2) (chamfer top_right)))""")
    svg = action.draw.placement(part, land, False)
    ET.fromstring(svg)
    assert 'M-50 -25A25 25 0 0 1 -25 -50L30 -50L50 -30' in svg


def test_pin_and_physical_views_independent(tmp_path, part):
    footprint = tmp_path / "footprint.kicad_mod"
    footprint.write_text(LAND)
    views, gaps, coords = action.prepare(part, footprint, "complete")
    assert not gaps and coords and set(views) == set(action.TITLES)
    assert ET.fromstring(views["a4"]).get("width") == "297mm"
    assert "S &amp; D" in views["pins"]
    assert "rotate(-90)" in views["placement"]
    assert "6.00" in views["dimensions"]
    part["pins"] = {str(n): dict(number=n, name=f"P{n}") for n in [10, 2, 1]}
    part.pop("dimensions_mm")
    views, gaps, _ = action.prepare(part, footprint, "complete")
    assert views["pins"].index(">P2<") < views["pins"].index(">P10<")
    assert "pinout" in gaps and "pad_map" in views
    assert "dimensions" in gaps and "a4" not in views


@pytest.mark.parametrize("shape", ["custom", "trapezoid"])
def test_unsupported_pad_skips_only_board(tmp_path, part, shape):
    file = tmp_path / "example"
    file.write_text(LAND.replace("smd rect", "smd " + shape))
    views, gaps, coords = action.prepare(part, file)
    assert "Unsupported pad" in gaps["placement"] and not coords
    assert "a4" in views and "placement" not in views


def test_off_board_and_geometry_hold(part):
    views, gaps, _ = action.prepare(dict(part, pcb_mountable=False))
    assert "a4" in views and "Off-board" in gaps["placement"]
    views, gaps, _ = action.prepare(dict(part, diagram_geometry_unverified=True))
    assert set(views) == {"identification", "pins"} and "hold" in gaps["dimensions"]


def test_publishing_cache_repair_and_retirement(tmp_path, monkeypatch, part):
    directory = tmp_path / "parts" / part["id"]
    directory.mkdir(parents=True)
    record = directory / "working.yaml"
    record.write_text(yaml.safe_dump(part))
    calls = []

    def export(folder, views, cells, title):
        calls.append(title)
        for key, text in views.items():
            (folder / f"{key}.svg").write_text(text, encoding="utf8")
            (folder / f"{key}.png").write_bytes(b"image")
        if "a4" in views:
            (folder / "a4.pdf").write_bytes(b"%PDF-")

    monkeypatch.setattr(action, "_export", export)
    result = action.build(directory)
    assert result == action.build(directory) and len(calls) == 1
    target = directory / "data/drawings"
    (target / "a4.pdf").unlink()
    assert audit(tmp_path)["missing"]["a4"] == 1
    action.build(directory)
    assert len(calls) == 2 and audit(tmp_path)["missing"]["a4"] == 0
    (target / "dimensions.svg").write_text("manually changed")
    part.pop("dimensions_mm")
    record.write_text(yaml.safe_dump(part))
    action.build(directory)
    assert not (target / "a4.pdf").exists()
    assert (target / "dimensions.svg").read_text() == "manually changed"


def test_cad_digest_checked(tmp_path, part):
    directory = tmp_path / part["id"]
    cad = directory / "data/kicad"
    cad.mkdir(parents=True)
    (cad / "footprint.kicad_mod").write_text(LAND)
    (cad / "manifest.json").write_text(json.dumps(dict(oomp_id=part["id"], status="complete",
        assets=[dict(file="footprint.kicad_mod", kind="machine_solder", sha256="bad")])))
    with pytest.raises(ValueError, match="Unverified"):
        action.sources(directory, part)


def test_unbuilt_definition_visible_in_coverage(tmp_path):
    source = tmp_path / "config/zcode_part_details/electronic_example"
    source.mkdir(parents=True)
    (source / "working.yaml").write_text("id: electronic_example")
    summary = audit(tmp_path)
    assert summary["unbuilt"] == summary["parts"] == 1
    assert "Component not built" in (tmp_path / "report/drawing_coverage.csv").read_text(encoding="utf8")
