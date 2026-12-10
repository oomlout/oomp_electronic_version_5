import working_svg
import pytest
import yaml
from pathlib import Path
from zcode_part_details import read_definition
import working_oomp
import working_oomp_populate_svg
from kicad_agents import intake_render
import json


def test_yc164_outline_uses_datasheet_dimensions_and_pin_pairs(monkeypatch):
    calls = []
    monkeypatch.setattr(working_svg.opsvg, 'se', lambda thing, **kwargs: calls.append(kwargs))
    part = {'taxonomy_2': 'resistor_array', 'taxonomy_3': '4_x_0603_convex',
            'manufacturer': 'YAGEO', 'part_number_manufacturer': 'YC164-JR-0733RL',
            'zcode_part_source': 'source.yaml', 'diagram_evidence': 'YAGEO YC/TC pp. 5–6',
            'package_marking': {'text': '330'}}
    working_svg._add_component_outline(part, width=32, height=16)
    pins = {p['number']: p for p in part['diagram_pin_positions']}
    assert len(pins) == 8
    for n in range(1, 5):
        assert pins[str(n)]['pos'][0] == pins[str(n + 4)]['pos'][0]
        assert pins[str(n)]['pos'][1] == -pins[str(n + 4)]['pos'][1]
    assert pins['1']['size'][:2] == pytest.approx([6.5, 3])
    assert pins['2']['pos'][0] - pins['1']['pos'][0] == pytest.approx(8)
    assert working_svg._smd_main_marking(part) == '330'
    assert len([call for call in calls if call.get('css_class') == 'pad']) == 8
    calls.clear()
    working_svg._draw_schematic_symbol(part, show_labels=True)
    labels = [call['text'] for call in calls if call.get('shape') == 'text']
    assert labels == ['1', '5', '2', '6', '3', '7', '4', '8']
    assert len([call for call in calls if call.get('shape') == 'rect']) == 4


def test_sourced_resistor_uses_evidenced_marking_including_blank():
    part = {"taxonomy_2": "resistor", "taxonomy_3": "0603", "taxonomy_4": "240_ohm", "zcode_part_source": "source.yaml"}
    assert working_svg._smd_main_marking(part) == ""
    part["package_marking"] = {"text": "241"}
    assert working_svg._smd_main_marking(part) == "241"
    part["package_marking"] = {"text": ""}
    assert working_svg._smd_main_marking(part) == ""


def test_0603_drawing_requires_verified_resistor_geometry_and_kicad(tmp_path):
    source = Path(__file__).resolve().parents[2] / "config/zcode_part_details/electronic_resistor_0603_240_ohm/working.yaml"
    part = yaml.safe_load(source.read_text(encoding="utf-8"))
    path = tmp_path / "electronic_resistor_0603_240_ohm" / "working.yaml"
    path.parent.mkdir()
    path.write_text(yaml.safe_dump(part), encoding="utf-8")
    verified = read_definition(path)
    working_oomp_populate_svg.add_svg_details(verified)
    working_oomp.add_part_build_actions(verified, 0)
    actions = [action for key, block in verified.items()
               if key.startswith('oomlout_ai_roboclick_') for action in block['actions']]
    assert any(action.get('file_python') == 'kicad_agents/component_svg_action.py' for action in actions)
    part["kicad"]["machine_solder"] = "Resistor_SMD:R_0805_2012Metric"
    path.write_text(yaml.safe_dump(part), encoding="utf-8")
    with pytest.raises(ValueError, match="diagram_evidence"):
        read_definition(path)


@pytest.mark.parametrize('part_id', ['electronic_resistor_0805_0_22_ohm',
                                     'electronic_resistor_1206_0_12_ohm'])
def test_large_resistor_drawing_uses_verified_geometry_and_kicad(tmp_path, part_id):
    source = Path(__file__).resolve().parents[2] / 'config/zcode_part_details' / part_id
    part = yaml.safe_load((source / 'working.yaml').read_text(encoding='utf-8'))
    target = tmp_path / part_id
    target.mkdir()
    (target / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    (target / 'marking_specification.pdf').write_bytes((source / 'marking_specification.pdf').read_bytes())
    verified = read_definition(target / 'working.yaml')
    working_oomp_populate_svg.add_svg_details(verified)
    working_oomp.add_part_build_actions(verified, 0)
    actions = [action for key, block in verified.items()
               if key.startswith('oomlout_ai_roboclick_') for action in block['actions']]
    assert any(action.get('file_python') == 'kicad_agents/component_svg_action.py' for action in actions)
    part['kicad']['machine_solder'] = 'Resistor_SMD:R_0603_1608Metric'
    (target / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    with pytest.raises(ValueError, match='diagram_evidence'):
        read_definition(target / 'working.yaml')


def test_unmarked_0402_render_uses_part_datasheet_and_verified_geometry():
    root = Path(__file__).resolve().parents[2]
    part_id = 'electronic_resistor_0402_13000_ohm'
    part = read_definition(root / 'config/zcode_part_details' / part_id / 'working.yaml')
    recipes = json.loads((root / 'source_file/display_render/recipes.json').read_text(encoding='utf-8'))
    model = recipes['electronic_resistor_0402_0_ohm']['model']
    report = {'models': [{'footprint': part['kicad']['machine_solder'],
                          'file': 'kicad_models/' + model['relative_path'], 'sha256': model['sha256']}]}
    recipe = intake_render.intake_recipe(part, report, root / 'parts' / part_id, recipes)
    assert recipe['marking']['policy'] == 'none'
    assert recipe['marking']['evidence']['page'] == 3
    assert part_id in recipe['marking']['evidence']['file']
    part['dimensions_mm']['height'] = 0.7
    with pytest.raises(ValueError, match='matching nominal model dimensions'):
        intake_render.intake_recipe(part, report, root / 'parts' / part_id, recipes)


def test_unmarked_0603_capacitor_uses_sourced_height_and_marking():
    root = Path(__file__).resolve().parents[2]
    part_id = 'electronic_capacitor_0603_110_pico_farad'
    part = read_definition(root / 'config/zcode_part_details' / part_id / 'working.yaml')
    recipes = json.loads((root / 'source_file/display_render/recipes.json').read_text(encoding='utf-8'))
    model = recipes[part['package_marking']['template_part_id']]['model']
    report = {'models': [{'footprint': part['kicad']['machine_solder'],
                          'file': 'kicad_models/' + model['relative_path'], 'sha256': model['sha256']}]}
    recipe = intake_render.intake_recipe(part, report, root / 'parts' / part_id, recipes)
    assert recipe['marking']['policy'] == 'unmarked_illustration'
    assert recipe['marking']['text'] == ''
    assert recipe['marking']['evidence']['page'] == 2
    assert recipe['model']['display_scale_xyz'] == [1., 1., 1.]
    report['models'][0]['sha256'] = '0' * 64
    with pytest.raises(ValueError, match='model does not match'):
        intake_render.intake_recipe(part, report, root / 'parts' / part_id, recipes)
