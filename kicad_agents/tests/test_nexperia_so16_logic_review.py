import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('family,number,anchors', [
    ('14_stage_binary_ripple_counter_oscillator', 'hef4060bt_653', {1: 'Q11', 7: 'Q3', 9: 'CEXT', 11: 'RS', 16: 'VDD'}),
    ('dual_jk_flip_flop_set_reset', 'hef4027bt_653', {1: '2Q', 2: '2Q_N', 7: '2SD', 14: '1Q_N', 15: '1Q'}),
    ('parallel_in_serial_out_shift_register', 'hef4014bt', {1: 'P7', 9: 'PE', 10: 'CP', 12: 'O6'}),
    ('parallel_in_serial_out_shift_register', 'hef4021bt_653', {1: 'D7', 9: 'PL', 10: 'CP', 12: 'Q6'}),
    ('serial_in_parallel_out_shift_register_latched_tri_state', '74hc4094d_653', {1: 'STR', 9: 'QS1', 10: 'QS2', 15: 'OE'}),
    ('triple_2_channel_analog_multiplexer_demultiplexer', 'hef4053bt_653', {1: '2Y1', 6: 'E', 7: 'VEE', 14: '1Z'}),
])
def test_datasheet_pin_anchors_and_guard(family, number, anchors):
    key = f'electronic_ic_logic_{family}_soic_16_nexperia_{number}'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert len(part['pins']) == 16
    assert {i: part['pins'][f'pin_{i}']['name'] for i in anchors} == anchors
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14='nexperia',
                taxonomy_15=number, kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert 'Nexperia SO16' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_unrelated_logic_not_guarded():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'nexperia', 'taxonomy_15': 'unrelated'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
