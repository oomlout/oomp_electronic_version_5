import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('family,vendor,number,count,anchors', [
    ('spdt_analog_switch_soic_8', 'vishay_intertech', 'dg419dy_t1_e3', 8, {1: 'D', 2: 'S1', 6: 'IN', 8: 'S2'}),
    ('16_bit_bus_buffer_tri_state_tssop_48', 'onsemi', '74lcx16244mtdx', 48, {1: 'OE1_N', 24: 'OE4_N', 25: 'OE3_N', 48: 'OE2_N'}),
    ('4_to_16_line_decoder_demultiplexer_latched_soic_24_300mil', 'texas_instruments', 'cd74hc4514m96', 24, {1: 'LE', 13: 'Y13', 16: 'Y14', 21: 'A2', 23: 'E_N'}),
    ('octal_bus_buffer_tri_state_tssop_20', 'onsemi', '74vhct244amtcx', 20, {1: 'OE1_N', 3: 'O4', 11: 'I7', 19: 'OE2_N'}),
    ('octal_bus_transceiver_tri_state_tssop_24', 'texas_instruments', 'sn74lvcc4245apwr', 24, {1: 'VCCA', 13: 'GND', 22: 'OE_N', 23: 'NC', 24: 'VCCB'}),
])
def test_datasheet_anchors_and_guard(family, vendor, number, count, anchors):
    key = f'electronic_ic_logic_{family}_{vendor}_{number}'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert len(part['pins']) == count
    assert {i: part['pins'][f'pin_{i}']['name'] for i in anchors} == anchors
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14=vendor,
                taxonomy_15=number, kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert 'Logic device' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_tpic_pinout_uses_manufacturer_figures_to_resolve_table_typo():
    key = 'electronic_ic_logic_power_logic_octal_shift_register_driver_soic_20_300mil_texas_instruments_tpic6b595dwr'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert len(part['pins']) == 20
    assert part['pins']['pin_13']['name'] == 'SRCK'
    assert part['pins']['pin_15']['name'] == 'DRAIN5'
    assert part['pins']['pin_1']['type'] == 'no_connect'
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14='texas_instruments',
                taxonomy_15='tpic6b595dwr', kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert 'Logic device' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_unrelated_part_not_guarded():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'unrelated'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
