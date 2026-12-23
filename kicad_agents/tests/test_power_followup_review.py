import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('family,vendor,number,anchors', [
    ('buck_converter_soic_8', 'xlsemi', 'xl1509_5_0e1', {1: 'VIN', 4: 'ON_OFF_N', 8: 'GND'}),
    ('linear_voltage_regulator_dfn_8', 'diodes', 'ap7361c_3_3v', {1: 'OUT', 3: 'NC', 4: 'GND', 5: 'EN', 8: 'IN'}),
    ('processor_supervisor_watchdog_soic_8', 'maxlinear', 'sp706sen_l_tr', {1: 'MR_N', 5: 'PFO_N', 6: 'WDI', 7: 'RESET_N', 8: 'WDO_N'}),
    ('high_side_power_switch_with_flag_tsot_23_5', 'richtek', 'rt9742cgj5', {1: 'VOUT', 3: 'FLG_N', 4: 'EN', 5: 'VIN'}),
    ('linear_voltage_regulator_5_volt_sot_89_3', 'utc_unisonic_tech', '78l05g_ab3_r', {1: 'OUT', 2: 'GND', 3: 'IN'}),
    ('power_factor_correction_controller_soic_16', 'texas_instruments', 'uc3854dwtr', {1: 'GND', 9: 'VREF', 15: 'VCC', 16: 'GTDRV'}),
    ('linear_voltage_regulator_3_3_volt_sot_89_3', 'holtek_semicon', 'ht7533_1', {1: 'GND', 2: 'VIN', 3: 'VOUT'}),
])
def test_datasheet_pins_and_guard(family, vendor, number, anchors):
    key = f'electronic_ic_power_management_{family}_{vendor}_{number}'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert {i: part['pins'][f'pin_{i}']['name'] for i in anchors} == anchors
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14=vendor,
                taxonomy_15=number, kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert 'Power device' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


@pytest.mark.parametrize('number', ['se5218', 'se5218alg'])
def test_unidentified_regulator_stays_guarded(number):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': '', 'taxonomy_15': number,
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert 'Power device' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_ap7361_does_not_publish_misleading_four_sided_drawing():
    key = 'electronic_ic_power_management_linear_voltage_regulator_dfn_8_diodes_ap7361c_3_3v'
    part = {'package_drawing': {'old': 'four-sided'}}
    unmatched_extras(extras_dict={key: part})
    assert 'package_drawing' not in part
    assert part['dimensions_mm']['height'] == 0.6


def test_uc3854_uses_wide_package_dimensions():
    key = 'electronic_ic_power_management_power_factor_correction_controller_soic_16_texas_instruments_uc3854dwtr'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 10.3, 'width': 7.5}


def test_unrelated_part_not_guarded():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'unrelated'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
