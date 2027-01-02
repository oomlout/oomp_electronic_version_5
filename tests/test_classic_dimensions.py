"""Exercise new recipes against tiny isolated part directories, including old files."""
import json
from pathlib import Path

import pytest
import yaml
from jinja2 import Template
from PIL import Image

import working_oomp
import working_svg
from helper.dimension import classic, reviewed
from helper.label.layout import drawing_identity
from kicad_agents import engineering_action as action
from kicad_agents.drawing_audit import inspect_part
from kicad_agents.web_manifest_action import build_web_manifest
from oomp import alpha_identifiers
from working_oomp_populate_svg import add_svg_details


@pytest.fixture
def part():
    key = "electronic_resistor_0603_2_7_ohm"
    item = dict(id=key, name=key, taxonomy_1="electronic", taxonomy_2="resistor",
                taxonomy_3="0603", part_number_manufacturer="RS-03L2R7JT",
                manufacturer="FH", name_short="Test 2.7 ohm",
                **alpha_identifiers(key))
    add_svg_details(item)
    working_oomp.add_part_page_details(item)
    return item


def save(tmp_path, part):
    directory = tmp_path / "parts" / part["id"]
    (directory / "data").mkdir(exist_ok=True, parents=True)
    (directory / "working.yaml").write_text(yaml.safe_dump(part), encoding="utf8")
    return directory


def page(part):
    path = Path("source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2")
    return Template(path.read_text(encoding="utf8")).render(
        p=dict(part, engineering_sheet_file="a4.pdf", drawing_contact_file="contact_sheet.png"))


def test_new_recipe_separates_legacy_pass_and_engineering(tmp_path, monkeypatch, part):
    assert part["part_page"]["dimension_route"] == classic.REFERENCE
    assert not reviewed.reviewed_dimensions(part) and not reviewed.summary_size(part)
    before = working_oomp.add_part_build_actions(part, 0)
    assert working_oomp.add_engineering_action(part, before) == before + 1
    jobs = [part[f"oomlout_ai_roboclick_{n}"] for n in range(1, before+2)]
    assert jobs[-1]["file_test"] == ""
    assert jobs[-1]["actions"][0]["file_python"].endswith("/engineering_action.py")
    job = next(j for j in jobs if "component_svg_action.py" in str(j))
    assert job["file_test"] == "data/working_svg_square_pins_300.png"
    assert "dimensioned" not in str(job) and "data/drawings" not in str(job)
    assert "data/drawings/dimensions_300.png" in str(part["part_page"]["file_previews"])
    assert "Catalogue reference only" in page(part) and "data/drawings/a4.pdf" in page(part)
    monkeypatch.setattr(working_svg, "__file__", str(tmp_path / "working_svg.py"))

    def extras():
        save(tmp_path, part)
        item, = working_svg.get_parts({"part_id": part["id"]}, "project")
        return {d["filename_extra"] for d in item["svg_details"]}

    assert "assembly" in extras() and not set(classic.VIEWS) & extras()
    part["part_page"].pop("dimension_route")
    assert set(classic.VIEWS) <= extras()  # Already-running jobs retain their inputs.


@pytest.mark.parametrize("fields,reason", [
    (dict(dimensions_mm={"length": 10, "width": 5}), "default"),
    (dict(taxonomy_2="display", dimensions_mm={"length": 80, "width": 36}), "default"),
    (dict(dimensions_mm={"length": 10}), "Missing"),
    (dict(dimensions_mm={"length": 1, "width": -1}), "Invalid"),
    (dict(diagram_geometry_unverified=True), "hold"),
    (dict(manufacturer="Texas Instruments", part_number_manufacturer="TLVH431AQDBZR",
          dimensions_mm={"length": 2, "width": 1, "height": 1.2}), "conflicting"),
    (dict(id="electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12"),
     "Order code"),
    (dict(taxonomy_2="connector", taxonomy_3="header", taxonomy_4="1_27_mm_pitch",
          taxonomy_6="dual_row_100_pin", dimensions_mm={"length": 254, "width": 2.48}), "pitch"),
])
def test_holds_never_use_reference_fallback(part, fields, reason):
    part.update(fields)
    working_oomp.add_part_page_details(part)
    assert classic.select(part)[0] == classic.HELD
    assert reason in part["part_page"]["dimension_gap"]
    text = page(part)
    assert "Package dimensions withheld" in text and "Nominal dimensions" not in text
    assert "data/drawings/a4.pdf" not in text


def test_reference_projection_is_qualified_and_true_to_scale(part):
    part["dimensions_mm"]["height"] = .45
    p = classic.envelope(part)
    assert p.sources["qualification"] == classic.REFERENCE
    assert (p.length, p.width, p.height) == (1.6, .8, .45)
    assert not p.features and "series" not in p.sources
    for svg in (action.draw.dimensions(part, profile=p),
                action.draw.engineering_sheet(part, None, profile=p)):
        assert "0.45 REF" in svg and "Nominal reference only" in svg
        assert 'class="extension"' in svg and 'stroke-width="0.13"' in svg
        assert all(token in svg for token in drawing_identity(part))


@pytest.fixture
def exports(monkeypatch):
    calls = []

    def export(folder, views, cells, title):
        calls.append(list(views))
        for key, text in views.items():
            (folder / (key + ".svg")).write_text(text, encoding="utf8")
            for suffix in (".png", "_300.png"):
                Image.new("RGB", (24, 12), (len(calls), 0, 0)).save(folder / (key + suffix))
        if "a4" in views:
            (folder / "a4.pdf").write_bytes(b"%PDF-stub")
        Image.new("RGB", (16, 16)).save(folder / "contact_sheet.png")

    monkeypatch.setattr(action, "_export", export)
    return calls


def test_classic_cache_repairs_promotion_and_withdrawal(tmp_path, part, exports):
    folder = save(tmp_path, part)
    data = folder / "data"
    png = data / "working_svg_dimensioned.png"
    png.write_bytes(b"old image")
    unrelated = data / "working_svg_square_pins_300.png"
    unrelated.write_bytes(b"existing thumbnail")
    first = action.build(folder)
    assert first["dimension_route"] == classic.REFERENCE
    assert first["views"] == ["dimensions", "a4"]
    assert "dimension_source" in first and first["cad_status"] == "missing"
    assert inspect_part(folder, True)["dimension_route"] == classic.REFERENCE
    for extra, key in classic.VIEWS.items():
        for suffix in classic.SUFFIXES:
            assert (data / ("working_svg_"+extra+suffix)).read_bytes() == (
                data / "drawings" / (key+suffix)).read_bytes()
    times = {f: f.stat().st_mtime_ns for f in data.rglob("*") if f.is_file()}
    assert action.build(folder) == first and all(f.stat().st_mtime_ns == t for f, t in times.items())
    png.write_bytes(b"changed old image")
    (data / "working_svg_dimensioned_titles_300.png").unlink()
    action.build(folder)
    assert len(exports) == 1 and png.read_bytes() == (data/"drawings/dimensions.png").read_bytes()
    assert (data / "working_svg_dimensioned_titles_300.png").is_file()
    (data / "drawings/dimensions.png").write_bytes(b"damaged")
    action.build(folder)
    assert len(exports) == 2
    part["dimensions_mm"]["height"] = .55
    save(tmp_path, part)
    action.build(folder)
    assert len(exports) == 3 and "0.55 REF" in (data/"working_svg_dimensioned.svg").read_text()
    # The same generated record can acquire an exact new review later.
    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(reviewed._reviews(), part["id"], dict(
            order=part["part_number_manufacturer"], reference="Exact drawing", note="Checked",
            dimensions_mm={"length": 1.55, "width": .75}))
        result = action.build(folder)
        assert result["dimension_route"] == "reviewed" and "identification" in result["views"]
        assert "1.55" in (data/"working_svg_dimensioned.svg").read_text()
    part["diagram_geometry_unverified"] = True
    working_oomp.add_part_page_details(part)
    save(tmp_path, part)
    custom = data / "working_svg_dimensioned.svg"
    custom.write_text("hand edited")
    assert action.build(folder)["dimension_route"] == classic.HELD
    assert not png.exists() and not (data/"drawings/a4.pdf").exists()
    assert not (data/"working_svg_contact_sheet.png").exists()
    assert unrelated.read_bytes() == b"existing thumbnail" and custom.read_text() == "hand edited"
    assert inspect_part(folder, True)["dimensions"] == "missing"
    web = build_web_manifest({"directory": str(folder)})
    assert web["highlights"]["dimensions_mm"] == {}
    assert not any("working_svg_dimensioned" in f["path"] for f in web["files"])


def test_web_page_uses_canonical_paths_only(tmp_path, part, exports):
    folder = save(tmp_path, part)
    action.build(folder)
    readme = folder/"README.md"
    readme.write_text(page(part), encoding="utf8")
    web = build_web_manifest({"directory": str(folder)})
    assert web["highlights"]["dimension_route"] == classic.REFERENCE
    assert any(f["path"] == "data/working_svg_dimensioned.svg" for f in web["files"])
    text = readme.read_text(encoding="utf8")
    assert "working_svg_dimensioned" not in text and "data/drawings/dimensions.svg" in text


def test_reference_copper_is_independent_and_hash_checked(tmp_path, part, exports):
    folder = save(tmp_path, part)
    cad = folder / "data/kicad"
    cad.mkdir()
    module = cad / "selected.kicad_mod"
    module.write_text('(footprint "verified" (layer "F.Cu") '
                      '(pad "1" smd rect (at 5 6) (size 7 8) (layers "F.Cu")))')
    (cad / "manifest.json").write_text(json.dumps(dict(
        oomp_id=part["id"], status="complete",
        assets=[dict(kind="machine_solder", file=module.name, sha256=action.digest(module.read_bytes()))])))
    result = action.build(folder)
    assert result["footprint"] == "machine_solder"
    svg = (folder / "data/drawings/a4.svg").read_text(encoding="utf8")
    assert "Verify pin mapping" in svg and "1.60 REF" in svg and "7.00 REF" not in svg
    module.write_text("different")
    with pytest.raises(ValueError, match="Unverified"):
        action.build(folder)
    part["pcb_mountable"] = False
    save(tmp_path, part)
    assert action.build(folder)["cad_status"] == "not_applicable"
    assert "PCB view omitted" in (folder / "data/drawings/a4.svg").read_text(encoding="utf8")


def test_explicit_hold_without_any_diagrams_still_gets_gap_record(tmp_path, part, exports):
    part.pop("svg_details")
    part["diagram_geometry_unverified"] = True
    working_oomp.add_part_page_details(part)
    n = working_oomp.add_part_build_actions(part, 0)
    assert "component_svg_action.py" not in str(part)
    assert working_oomp.add_engineering_action(part, n) == n + 1
    folder = save(tmp_path, part)
    assert action.build(folder)["gaps"] == {"dimensions": "Explicit geometry hold"}
    assert not exports
