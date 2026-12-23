import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('family,number,count,anchors', [
    ('octal_fet_bus_switch_soic_20_300mil', 'sn74cbt3244dwr', 20, {1: '1OE_N', 3: '2B4', 18: '1B1', 19: '2OE_N'}),
    ('octal_fet_bus_switch_tssop_20', 'sn74cbtlv3245apwr', 20, {1: 'NC', 2: 'A1', 11: 'B8', 19: 'OE_N'}),
    ('quad_2_channel_fet_multiplexer_ssop_16_4_4mm', 'sn74cb3q3257dbqr', 16, {1: 'S', 4: '1A', 9: '3A', 15: 'OE_N'}),
])
def test_datasheet_pin_anchors_and_guard(family, number, count, anchors):
    key = f'electronic_ic_logic_{family}_texas_instruments_{number}'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert len(part['pins']) == count
    assert {i: part['pins'][f'pin_{i}']['name'] for i in anchors} == anchors
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14='texas_instruments',
                taxonomy_15=number, kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert 'TI bus switch' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_unrelated_part_not_guarded():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'unrelated'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
