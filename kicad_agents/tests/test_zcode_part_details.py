import json

import pytest
import yaml

import working_oomp
import working_oomp_populate
import zcode_part_details as intake
from kicad_agents import zcode_part_assets as assets


PART = "electronic_resistor_0603_240_ohm"


def test_yageo_yc164_five_percent_markings_match_resistance():
    for path in (intake.ROOT / intake.SOURCE).glob('*resistor_array*/working.yaml'):
        part = intake.read_definition(path)
        if part.get('part_number_manufacturer', '').startswith('YC164-JR-') and part.get('package_marking'):
            # Yageo YC/TC V.11, p.3 specifies two significant digits and a multiplier.
            value = int(part['taxonomy_4'].removesuffix('_ohm'))
            if value >= 10:
                code = part['package_marking']['text']
                assert len(code) == 3 and code.isdigit()
                assert int(code[:2]) * 10 ** int(code[2]) == value, path


def definition(root):
    path = root / intake.SOURCE / PART / "working.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump({
        "taxonomy_2": "resistor", "taxonomy_3": "0603", "taxonomy_4": "240_ohm",
        "dimensions_mm": {"length": 1.6, "width": 0.8},
        "drawing_handoff": {"reference": "Integration fixture, nominal body envelope."},
    }), encoding="utf-8")
    return path


def test_single_definition_and_collisions(tmp_path, monkeypatch):
    path = definition(tmp_path)
    monkeypatch.setattr(intake, "ROOT", tmp_path)
    monkeypatch.chdir(tmp_path)
    working_oomp_populate.main(exact_part_id=PART, check_definition=True)
    assert not (tmp_path / "parts_source").exists()
    working_oomp_populate.main(exact_part_id=PART)
    source = tmp_path / "parts_source" / PART / "working.yaml"
    original = source.read_bytes()
    working_oomp_populate.main(exact_part_id=PART)
    assert source.read_bytes() == original
    part = yaml.safe_load(original)
    assert part["dimensions_mm"] == {"length": 1.6, "width": 0.8}
    assert "svg_details" not in part
    assert intake.load_definitions([], root=tmp_path)[0]["zcode_part_source"] == part["zcode_part_source"]
    with pytest.raises(ValueError, match="already defined"):
        intake.load_definitions([part], root=tmp_path)
    source.write_text("name: existing\n", encoding="utf-8")
    with pytest.raises(ValueError, match="belongs to another source"):
        working_oomp_populate.main(exact_part_id=PART)
    assert source.read_text(encoding="utf-8") == "name: existing\n"
    with path.open("a", encoding="utf-8") as out:
        out.write("file_copy: []\n")
    with pytest.raises(ValueError, match="unsupported part field"):
        intake.read_definition(path)


def test_full_population_includes_the_new_definition(tmp_path, monkeypatch):
    import action_dedupe_datasheets as dedupe

    definition(tmp_path)
    monkeypatch.setattr(intake, "ROOT", tmp_path)
    records = []
    monkeypatch.setattr(working_oomp_populate, "write_extras", records.extend)
    monkeypatch.setattr(dedupe, "collect_common_with_keys", dict)
    monkeypatch.setattr(dedupe, "restore_common_with_keys", lambda *args, **kwargs: None)
    monkeypatch.setattr(dedupe, "deduplicate", lambda **kwargs: None)
    working_oomp_populate.main()
    additions = [row for row in records if row.get("zcode_part_source")]
    assert len(additions) == 1
    assert intake.build_oomp_id(additions[0]) == PART
    assert any(row.get("taxonomy_2") == "ic" for row in records)


def test_add_creates_only_one_source_and_preserves_it_on_retry(tmp_path):
    text = definition(tmp_path / "proposed").read_text(encoding="utf-8")
    root = tmp_path / "catalogue"
    with pytest.raises(ValueError, match="unsupported part field"):
        intake.add_definition(text + "file_copy: []\n", root=root)
    assert list((root / intake.SOURCE).iterdir()) == []
    created = intake.add_definition(text, root=root)
    assert created == root / intake.SOURCE / PART / "working.yaml"
    assert [item for item in root.rglob("*") if item.is_file()] == [created]
    assert created.read_text(encoding="utf-8") == text
    with pytest.raises(FileExistsError):
        intake.add_definition(text, root=root)
    [part] = intake.load_definitions([], root=root)
    import working_oomp_populate_svg
    working_oomp_populate_svg.add_svg_details(part)
    assert "svg_details" not in part


def test_add_accepts_research_folder_without_overwriting(tmp_path):
    text = definition(tmp_path / "proposal").read_text(encoding="utf-8")
    root = tmp_path / "catalogue"
    research = root / intake.SOURCE / PART / "research"
    research.mkdir(parents=True)
    (research / "datasheet.pdf").write_bytes(b"research")
    created = intake.add_definition(text, root=root)
    assert (research / "datasheet.pdf").read_bytes() == b"research"
    assert created.read_text(encoding="utf-8") == text
    with pytest.raises(FileExistsError):
        intake.add_definition(text, root=root)


def test_pinned_step_verification_and_offline_rerun(tmp_path, monkeypatch):
    import hashlib
    from io import BytesIO

    blob = b"ISO-10303-21;\nmodel fixture"
    url = "https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/9.0.0/Fixture.3dshapes/Test.step"
    record = {"kicad": {"machine_solder": "Fixture:Test"},
              "kicad_step": {"url": url, "sha256": hashlib.sha256(blob).hexdigest()}}
    report = {"models": [], "issues": []}
    monkeypatch.setattr(assets, "urlopen", lambda *args, **kwargs: BytesIO(b"HTML error page"))
    assets.collect_pinned_step(record, tmp_path, report)
    assert report["issues"] and not list(tmp_path.rglob("*.step"))
    monkeypatch.setattr(assets, "urlopen", lambda *args, **kwargs: BytesIO(blob))
    report = {"models": [], "issues": []}
    assets.collect_pinned_step(record, tmp_path, report)
    assert (tmp_path / report["models"][0]["file"]).read_bytes() == blob
    monkeypatch.setattr(assets, "urlopen", lambda *args, **kwargs: pytest.fail("downloaded cached STEP"))
    offline = {"models": [], "issues": []}
    assets.collect_pinned_step(record, tmp_path, offline)
    assert offline == report


def test_assets_are_sourced_and_reconciled(tmp_path, monkeypatch):
    # This fixture checks asset copying and intentionally uses a fake STEP;
    # rendering real geometry is covered by the intake render tests.
    monkeypatch.setattr('kicad_agents.intake_render.run', lambda *args: {'status': 'test_stub'})
    path = definition(tmp_path)
    path.with_name("datsheet.pdf").write_bytes(b"%PDF-test fixture")
    with path.open("a", encoding="utf-8") as out:
        out.write("kicad:\n  machine_solder: 'Resistor_SMD:R_0603_Test'\n")
    part = intake.read_definition(path)
    directory = tmp_path / "parts" / PART
    directory.mkdir(parents=True)
    part["md5_6_alpha_upper"] = "ABC123"
    (directory / "working.yaml").write_text(yaml.safe_dump(part), encoding="utf-8")
    lib = tmp_path / "library"
    model = lib / "Resistor_SMD.3dshapes" / "R_0603_Test.step"
    model.parent.mkdir(parents=True)
    model.write_bytes(b"existing library model fixture")
    installation = tmp_path / "kicad"
    (installation / "bin").mkdir(parents=True)
    (installation / "bin/kicad-cli.exe").touch()
    (installation / "share/symbols").mkdir(parents=True)
    footprint = installation / "share/footprints/Resistor_SMD.pretty/R_0603_Test.kicad_mod"
    footprint.parent.mkdir(parents=True)
    footprint.write_text('(footprint "test" (model "${KICAD9_3DMODEL_DIR}/Resistor_SMD.3dshapes/R_0603_Test.step" (rotate (xyz 0 0 90))))')

    monkeypatch.setenv("OOMP_KICAD_ROOT", str(installation))
    monkeypatch.setenv("OOMP_KICAD_3DMODEL_DIR", str(lib))
    report = assets.publish(directory, root=tmp_path)
    assert report["model_status"] == "available"
    copied = directory / "data" / report["models"][0]["file"]
    assert copied.read_bytes() == model.read_bytes()
    assert report["models"][0]["placement"]
    assert (directory / "data/datasheet.pdf").read_bytes() == path.with_name("datsheet.pdf").read_bytes()
    model.unlink()
    path.with_name("datsheet.pdf").unlink()
    report = assets.publish(directory, root=tmp_path)
    assert report["model_status"] == "unavailable"
    assert report["models"][0]["reference"].endswith("R_0603_Test.step")
    assert not copied.exists() and not (directory / "data/datasheet.pdf").exists()
    assert not list(directory.rglob("*.svg"))
    manifest = directory / "data/kicad/manifest.json"
    generated_footprint = manifest.parent / json.loads(manifest.read_text())["assets"][0]["file"]
    assert generated_footprint.is_file()
    monkeypatch.setenv("OOMP_KICAD_ROOT", str(tmp_path / "missing"))
    assets.publish(directory, root=tmp_path)
    assert json.loads(manifest.read_text())["assets"] == []
    assert not generated_footprint.exists()
    part["name"] = PART
    working_oomp.add_part_page_details(part)
    assert not part["part_page"]["diagrams"]
    count = working_oomp.add_part_build_actions(part, 0)
    actions = [action["file_python"] for number in range(1, count + 1)
               for action in part[f"oomlout_ai_roboclick_{number}"]["actions"]]
    assert actions == ["kicad_agents/zcode_part_assets.py", "kicad_agents/kicad_render_action.py"]
