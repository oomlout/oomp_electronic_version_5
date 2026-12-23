from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras
import pytest


def test_l86_m33_manufacturer_pinout_and_fallback_guard():
    part = {}
    key = 'electronic_sensor_gnss_module_quectel_l86_m33'
    unmatched_extras(extras_dict={key: part})
    names = ['RXD1', 'TXD1', 'GND', 'VCC', 'V_BCKP', '1PPS', 'FORCE_ON',
             'AADET_N', 'NC', 'RESET', 'EX_ANT', 'GND']
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 13)] == names
    assert len(part['pins']) == 12
    assert part['dimensions_mm'] == {'length': 18.4, 'width': 18.4, 'height': 6.95}
    assert 'package_drawing' not in part
    part.update(taxonomy_1='electronic', taxonomy_2='sensor', taxonomy_14='quectel', taxonomy_15='l86_m33',
                kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'L86-M33' in part['kicad_review_blocked']


@pytest.mark.parametrize('model,count,checks', [
    ('neo', 24, {1: 'SAFEBOOT_N', 3: 'TIMEPULSE', 8: 'RESET_N', 11: 'RF_IN',
                 14: 'LNA_EN', 20: 'TXD', 21: 'RXD', 24: 'GND'}),
    ('dan', 56, {9: 'RXD', 10: 'TXD', 16: 'RESET_N', 18: 'SAFEBOOT_N',
                 20: 'TIMEPULSE', 31: 'VCC_RF', 32: 'ANT_CTRL', 34: 'EXT_RF_IN',
                 39: 'LNA_EN', 52: 'VCC', 53: 'VCC', 55: 'V_BCKP', 56: 'GND'}),
])
def test_f10n_pin_assignments_and_fallback(model, count, checks):
    key = f'electronic_sensor_gnss_module_u_blox_{model}_f10n'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert len(part['pins']) == count
    assert {i: part['pins'][f'pin_{i}']['name'] for i in checks} == checks
    assert 'package_drawing' not in part
    part.update(taxonomy_1='electronic', taxonomy_2='sensor', taxonomy_14='u_blox',
                taxonomy_15=f'{model}_f10n', kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'GNSS module' in part['kicad_review_blocked']


def test_sam_m8q_pin_assignments_and_guard():
    key = 'electronic_sensor_gnss_module_u_blox_sam_m8q'
    part = {}
    unmatched_extras(extras_dict={key: part})
    names = ['GND', 'VCC_IO', 'V_BCKP', 'GND', 'GND', 'GND', 'TIMEPULSE',
             'SAFEBOOT_N', 'SDA', 'GND', 'GND', 'SCL', 'TXD', 'RXD', 'GND',
             'GND', 'VCC', 'RESET_N', 'EXTINT0', 'GND']
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 21)] == names
    assert len(part['pins']) == 20
    assert 'package_drawing' not in part
    part.update(taxonomy_1='electronic', taxonomy_2='sensor', taxonomy_14='u_blox',
                taxonomy_15='sam_m8q', kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'GNSS module' in part['kicad_review_blocked']
