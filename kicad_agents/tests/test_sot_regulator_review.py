import pytest
from pathlib import Path

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize(('key', 'pins'), [
    ('electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_3_microchip_mcp1700t_3302e_tt', ['GND', 'VOUT', 'VIN']),
    ('electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a', ['SW', 'GND', 'NC', 'VOUT', 'NC']),
    ('electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33', ['VIN', 'GND', 'EN', 'NC', 'VOUT']),
])
def test_regulator_pin_mapping_survives_population(key, pins):
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{n}']['name'] for n in range(1, len(pins) + 1)] == pins


@pytest.mark.parametrize(('vendor', 'number'), [
    ('microchip', 'mcp1700t_3302e_tt'), ('richtek', 'rt9080_33'),
    ('texas_instruments', 'tps613222a'),
])
def test_regulator_review_disables_fallback(vendor, number):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': vendor, 'taxonomy_15': number,
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert 'maximum package clearance' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_other_regulator_not_guarded():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'microchip', 'taxonomy_15': 'different_part'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part


def test_mcp1700_reviewed_land_pattern_and_exact_guard():
    key = 'electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_3_microchip_mcp1700t_3302e_tt'
    parts = {key: {}}
    apply_reviewed_masters(parts)
    assert parts[key]['kicad_sot_regulator_review_verified']
    assert parts[key]['kicad_land_pattern'] == 'microchip_mcp1700_tt'
    assert parts[key]['kicad_no_auto_hand_solder']
    assert not parts[key]['kicad']['allow_project_fallback']

    fp_path = Path('parts') / key / 'data/kicad/machine_solder'
    assert not list((fp_path.parent / 'hand_solder').glob('*.kicad_mod'))
    generated, = fp_path.glob('*.kicad_mod')
    fp = cad.sx.parse(generated.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == {
        '1': (-1.15, -.95), '2': (-1.15, .95), '3': (1.15, 0.)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.05, .65) for p in pads)
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-1.95, -2.05)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (1.95, 2.05)


def test_tps613222a_manufacturer_lands_and_exact_guard():
    key = 'electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a'
    parts = {key: {}}
    apply_reviewed_masters(parts)
    part = parts[key]
    assert part['kicad_sot_regulator_review_verified']
    assert part['kicad_land_pattern'] == 'ti_dbv0005a_tps613222a'
    assert part['kicad_pin_electrical_types'] == {'1': 'passive'}
    assert part['kicad_no_auto_hand_solder'] and not part['kicad']['allow_project_fallback']
    assert not part['kicad']['hand_solder']

    directory = Path('parts') / key / 'data/kicad'
    assert not list((directory / 'hand_solder').glob('*.kicad_mod'))
    generated, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(generated.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == {
        '1': (-1.3, -.95), '2': (-1.3, 0.), '3': (-1.3, .95), '4': (1.3, .95), '5': (1.3, -.95)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.1, .6) for p in pads)
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-2.1, -2.05)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (2.1, 2.05)
