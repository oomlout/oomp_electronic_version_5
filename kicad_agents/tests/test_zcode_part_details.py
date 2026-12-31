import json

import pytest
import yaml

import working_oomp
import working_oomp_populate
import zcode_part_details as intake
from kicad_agents import zcode_part_assets as assets


PART = "electronic_resistor_0603_240_ohm"


@pytest.mark.parametrize('key', [
    'electronic_ic_power_management_dual_linear_voltage_regulator_1_8_volt_3_3_volt_sot_23_6_diodes_incorporated_ap7312_1833w6_7',
    'electronic_ic_sensor_linear_hall_effect_sot_23_texas_instruments_drv5053vaqdbzr',
])
def test_custom_intake_checks_reviewed_hand_solder_before_build(key, monkeypatch):
    part = intake.read_definition(intake.ROOT / intake.SOURCE / key / 'working.yaml')
    monkeypatch.setattr(working_oomp_populate, 'legacy_options', lambda **kw: [])
    monkeypatch.setattr(working_oomp_populate, 'load_definitions', lambda *args: [part])
    working_oomp_populate.main(exact_part_id=key, check_definition=True)
    part['kicad']['hand_solder'] = ''
    with pytest.raises(ValueError, match='hand_solder'):
        working_oomp_populate.main(exact_part_id=key, check_definition=True)


def test_mic5225_pin_template_keeps_its_own_datasheet_and_drawing(tmp_path):
    key = 'electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr'
    source = intake.ROOT / intake.SOURCE / key / 'working.yaml'
    part = intake.read_definition(source)
    metadata = part['kicad_symbol_metadata']
    assert metadata['Datasheet'].endswith(f'/parts/{key}/data/datasheet.pdf')
    assert 'MIC5225-3.3YM5-TR' in metadata['Description']
    assert part['package_drawing']['pins'][0] == ['1', 'bottom', -.95, -1.1, .375, .6]
    invalid = yaml.safe_load(source.read_bytes())
    invalid['pins']['pin_4']['name'] = 'BYP'
    destination = tmp_path / key / 'working.yaml'
    destination.parent.mkdir()
    destination.write_text(yaml.safe_dump(invalid), encoding='utf-8')
    with pytest.raises(ValueError, match='diagram_evidence'):
        intake.read_definition(destination)


def test_kemet_high_capacitance_lands_and_guard(tmp_path):
    import shutil
    from kicad_agents import kicad_sexpr as sx
    from kicad_agents.kicad_library_agent import kemet_1210_high_capacitance_land_pattern

    master = sx.parse('''(footprint "test"
      (fp_line (start -0.7 -1.36) (end 0.7 -1.36) (layer "F.SilkS"))
      (fp_rect (start -2.3 -1.6) (end 2.3 1.6) (layer "F.CrtYd"))
      (pad "1" smd roundrect (at -1.475 0) (size 1.15 2.7) (roundrect_rratio 0.2))
      (pad "2" smd roundrect (at 1.475 0) (size 1.15 2.7) (roundrect_rratio 0.2))
      (model "C_1210.step"))''')
    result = kemet_1210_high_capacitance_land_pattern(master)
    pads = sx.children(result, 'pad')
    assert [[float(v) for v in sx.child(p, 'at')[1:3]] for p in pads] == [[-1.4, 0], [1.4, 0]]
    assert [[float(v) for v in sx.child(p, 'size')[1:3]] for p in pads] == [[1.4, 2.8], [1.4, 2.8]]
    assert all(str(p[3]) == 'rect' and not sx.child(p, 'roundrect_rratio') for p in pads)
    assert not sx.children(result, 'fp_line')
    assert sx.value(result, 'model') == 'C_1210.step'
    assert float(sx.child(sx.children(master, 'pad')[0], 'size')[1]) == 1.15
    with pytest.raises(ValueError, match='two-pad'):
        kemet_1210_high_capacitance_land_pattern(sx.parse('(footprint "invalid")'))

    part_id = 'electronic_capacitor_1210_100_micro_farad'
    source = intake.ROOT / intake.SOURCE / part_id
    dest = tmp_path / part_id
    shutil.copytree(source, dest)
    path = dest / 'working.yaml'
    definition = yaml.safe_load(path.read_text(encoding='utf-8'))
    assert intake.read_definition(path)['kicad_land_pattern'] == 'kemet_c1006_x5r_1210_ge_22uf'
    definition['kicad']['hand_solder'] = 'Capacitor_SMD:C_1210_3225Metric'
    path.write_text(yaml.safe_dump(definition), encoding='utf-8')
    with pytest.raises(ValueError, match='land pattern'):
        intake.read_definition(path)


def test_sourced_ncp1117_diagram_geometry_requires_matching_pinout(tmp_path):
    import shutil
    import working_svg

    part_id = 'electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_223_3_onsemi_ncp1117st50t3g'
    original = intake.ROOT / intake.SOURCE / part_id
    folder = tmp_path / part_id
    folder.mkdir()
    shutil.copyfile(original / 'datsheet.pdf', folder / 'datsheet.pdf')
    path = folder / 'working.yaml'
    source = yaml.safe_load((original / 'working.yaml').read_text(encoding='utf-8'))
    path.write_text(yaml.safe_dump(source), encoding='utf-8')
    part = intake.read_definition(path)
    assert part['package_drawing']['body'] == [6.5, 3.5]
    assert [pin[0] for pin in part['package_drawing']['pins']] == ['1', '2', '3', '2']
    assert part['package_drawing']['pins'][0][2] == -2.3
    assert working_svg._smd_main_marking(part) == '117-5'
    source['pins']['pin_3']['name'] = 'OUT'
    path.write_text(yaml.safe_dump(source), encoding='utf-8')
    with pytest.raises(ValueError, match='diagram_evidence requires'):
        intake.read_definition(path)


@pytest.mark.parametrize('part_id', [
    'electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg2305ux_7',
    'electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7',
    'electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg3415u_7',
])
def test_diodes_sot23_drawing_requires_verified_positions_and_dimensions(tmp_path, part_id):
    import shutil
    original = intake.ROOT / intake.SOURCE / part_id
    folder = tmp_path / part_id
    folder.mkdir()
    shutil.copyfile(original / 'datsheet.pdf', folder / 'datsheet.pdf')
    path = folder / 'working.yaml'
    source = yaml.safe_load((original / 'working.yaml').read_text(encoding='utf-8'))
    path.write_text(yaml.safe_dump(source), encoding='utf-8')
    drawing = intake.read_definition(path)['package_drawing']
    assert drawing['body'] == [2.9, 1.3]
    assert [(p[0], p[1], p[2]) for p in drawing['pins']] == [
        ('1', 'bottom', -.915), ('2', 'bottom', .915), ('3', 'top', 0)]
    source['pins']['pin_1']['name'] = 'D'
    path.write_text(yaml.safe_dump(source), encoding='utf-8')
    with pytest.raises(ValueError, match='diagram_evidence requires'):
        intake.read_definition(path)


def test_mcp73831_drawing_requires_reviewed_geometry_and_pinout(tmp_path):
    import shutil
    part_id = 'electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot'
    original = intake.ROOT / intake.SOURCE / part_id
    folder = tmp_path / part_id
    folder.mkdir()
    shutil.copyfile(original / 'datsheet.pdf', folder / 'datsheet.pdf')
    path = folder / 'working.yaml'
    source = yaml.safe_load((original / 'working.yaml').read_text(encoding='utf-8'))
    path.write_text(yaml.safe_dump(source), encoding='utf-8')
    drawing = intake.read_definition(path)['package_drawing']
    assert drawing['overall'] == [2.9, 2.8]
    assert drawing['body'] == [2.9, 1.6]
    assert [(pin[0], pin[1], pin[2]) for pin in drawing['pins']] == [
        ('1', 'bottom', -.95), ('2', 'bottom', 0), ('3', 'bottom', .95),
        ('4', 'top', .95), ('5', 'top', -.95)]
    source['pins']['pin_4']['name'] = 'PROG'
    path.write_text(yaml.safe_dump(source), encoding='utf-8')
    with pytest.raises(ValueError, match='diagram_evidence requires'):
        intake.read_definition(path)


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


def test_marking_secondary_pdf_is_local_and_valid(tmp_path):
    path = definition(tmp_path)
    part = yaml.safe_load(path.read_text(encoding="utf-8"))
    part["kicad"] = {"machine_solder": "Resistor_SMD:R_0603_1608Metric"}
    part["package_marking"] = {
        "text": "R47", "evidence_note": "Manufacturer marking table",
        "template_part_id": "electronic_resistor_0603_102000_ohm",
        "datasheet_page": 1, "evidence_pdf": "marking_specification.pdf",
    }

    def save():
        path.write_text(yaml.safe_dump(part), encoding="utf-8")

    save()
    with pytest.raises(ValueError, match="local PDF"):
        intake.read_definition(path)
    evidence = path.with_name("marking_specification.pdf")
    evidence.write_bytes(b"not a PDF")
    with pytest.raises(ValueError, match="local PDF"):
        intake.read_definition(path)
    evidence.write_bytes(b"%PDF-test fixture")
    assert intake.read_definition(path)["package_marking"]["evidence_pdf"] == evidence.name
    part["package_marking"]["evidence_pdf"] = "../marking_specification.pdf"
    save()
    with pytest.raises(ValueError, match="package_marking needs"):
        intake.read_definition(path)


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
def test_diodes_sot23_reflow_lands_match_manufacturer():
    import pytest
    from kicad_agents import kicad_sexpr as sx
    from kicad_agents.kicad_library_agent import diodes_sot23_ds36196_land_pattern

    master = sx.parse('''(footprint "SOT-23"
        (pad "1" smd roundrect (at -0.9375 -0.95) (size 1.475 0.6) (roundrect_rratio 0.2))
        (pad "2" smd roundrect (at -0.9375 0.95) (size 1.475 0.6) (roundrect_rratio 0.2))
        (pad "3" smd roundrect (at 0.9375 0) (size 1.475 0.6) (roundrect_rratio 0.2)))''')
    result = diodes_sot23_ds36196_land_pattern(master)
    actual = {str(p[1]): (tuple(map(float, sx.child(p, 'at')[1:3])),
                           tuple(map(float, sx.child(p, 'size')[1:3])), str(p[3]))
              for p in sx.children(result, 'pad')}
    assert actual == {'1': ((-1., -0.95), (0.9, 0.8), 'rect'),
                      '2': ((-1., 0.95), (0.9, 0.8), 'rect'),
                      '3': ((1., 0.), (0.9, 0.8), 'rect')}
    assert float(sx.child(sx.children(master, 'pad')[0], 'size')[1]) == 1.475
    with pytest.raises(ValueError):
        diodes_sot23_ds36196_land_pattern(sx.parse('(footprint "invalid")'))


def test_diodes_land_pattern_rejects_different_part(tmp_path):
    import shutil
    part_id = 'electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg2305ux_7'
    folder = tmp_path / part_id
    shutil.copytree(intake.ROOT / intake.SOURCE / part_id, folder)
    path = folder / 'working.yaml'
    definition = yaml.safe_load(path.read_text(encoding='utf-8'))
    assert intake.read_definition(path)['kicad_land_pattern'] == 'diodes_ds36196_sot23'
    definition['part_number_manufacturer'] = 'DMG2307L-7'
    path.write_text(yaml.safe_dump(definition), encoding='utf-8')
    with pytest.raises(ValueError, match='land pattern'):
        intake.read_definition(path)


@pytest.mark.parametrize(('part_id', 'mark'), [
    ('electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg2305ux_7', '23X'),
    ('electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7', 'G24'),
    ('electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmg3415u_7', '34P'),
])
def test_diodes_assembly_marking_uses_only_sourced_fixed_code(part_id, mark):
    import working_svg
    part = intake.read_definition(intake.ROOT / intake.SOURCE / part_id / 'working.yaml')
    assert working_svg._smd_main_marking(part) == mark
    part['package_marking'] = {}
    assert working_svg._smd_main_marking(part) == ''

