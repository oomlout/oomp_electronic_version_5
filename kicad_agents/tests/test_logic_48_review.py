import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


CASES = [
    ('16_bit_bus_buffer_tri_state_ssop_48_300mil', 'texas_instruments', 'sn74abt162244dlrg4', {1: '1OE', 24: '4OE', 25: '3OE', 47: '1A1', 48: '2OE'}),
    ('16_bit_bus_transceiver_tri_state_ssop_48_300mil', 'texas_instruments', 'sn74lvch16245adlr', {1: '1DIR', 24: '2DIR', 25: '2OE', 47: '1A1', 48: '1OE'}),
    ('16_bit_bus_transceiver_tri_state_ssop_48_300mil', 'texas_instruments', 'sn74lvth16245adlr', {1: '1DIR', 24: '2DIR', 25: '2OE', 47: '1A1', 48: '1OE'}),
    ('16_bit_d_type_flip_flop_tri_state_tssop_48', 'onsemi', '74lcx16374mtdx', {1: 'OE1', 24: 'OE2', 25: 'CP2', 47: 'I0', 48: 'CP1'}),
]


@pytest.mark.parametrize('family,mfr,number,anchors', CASES)
def test_part_specific_pins_and_review_guard(family, mfr, number, anchors):
    key = f'electronic_ic_logic_{family}_{mfr}_{number}'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert len(part['pins']) == 48
    assert {n: part['pins'][f'pin_{n}']['name'] for n in anchors} == anchors
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14=mfr,
                taxonomy_15=number, kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert '48-pin logic' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_unrelated_48_pin_logic_does_not_inherit_guard():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'unrelated'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
