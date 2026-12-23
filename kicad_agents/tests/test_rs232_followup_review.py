import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('package,mpn,count,checks', [
    ('soic_16', 'sp232een_l_tr', 16, {1: 'C1_PLUS', 7: 'T2OUT', 8: 'R2IN', 15: 'GND', 16: 'VCC'}),
    ('soic_16', 'sp3232eben_l_tr', 16, {1: 'C1_PLUS', 9: 'R2OUT', 13: 'R1IN', 14: 'T1OUT', 16: 'VCC'}),
    ('ssop_20_208mil', 'sp3223eea_l_tr', 20, {1: 'EN_N', 9: 'R2IN', 11: 'STATUS_N', 14: 'ONLINE_N', 20: 'SHUTDOWN_N'}),
    ('ssop_28_208mil', 'sp3243eea_l_tr', 28, {1: 'C2_PLUS', 18: 'R2OUT', 20: 'R2OUT_N', 21: 'STATUS_N', 23: 'ONLINE_N', 28: 'C1_PLUS'}),
])
def test_rs232_pins_and_fallback_guard(package, mpn, count, checks):
    key = f'electronic_ic_interface_rs_232_transceiver_{package}_maxlinear_{mpn}'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert len(part['pins']) == count
    assert {i: part['pins'][f'pin_{i}']['name'] for i in checks} == checks
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14='maxlinear',
                taxonomy_15=mpn, kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert 'RS-232' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


@pytest.mark.parametrize('key,manufacturer,mpn,count,checks', [
    ('electronic_ic_interface_can_controller_soic_28_nxp_semiconductors_sja1000t_n1_118',
     'nxp_semiconductors', 'sja1000t_n1_118', 28,
     {1: 'AD6', 5: 'RD_N_E', 16: 'INT_N', 17: 'RST_N', 19: 'RX0', 28: 'AD5'}),
    ('electronic_ic_interface_rs485_rs422_transceiver_dip_8_texas_instruments_sn75176bp',
     'texas_instruments', 'sn75176bp', 8,
     {1: 'R', 2: 'RE_N', 3: 'DE', 6: 'A', 7: 'B', 8: 'VCC'}),
])
def test_remaining_interface_pins_and_guard(key, manufacturer, mpn, count, checks):
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert len(part['pins']) == count
    assert {i: part['pins'][f'pin_{i}']['name'] for i in checks} == checks
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14=manufacturer,
                taxonomy_15=mpn, kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert 'Interface device' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']
