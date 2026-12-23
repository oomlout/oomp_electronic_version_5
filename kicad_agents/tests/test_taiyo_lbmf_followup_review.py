from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


def test_lbmf_unverified_lands_cannot_use_project_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'inductor',
            'taxonomy_14': 'taiyo_yuden', 'taxonomy_15': 'lbmf1608t100k',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'maximum body clearance' in part['kicad_review_blocked']


def test_lbmf_generator_removes_unverified_lead_geometry():
    key = 'electronic_inductor_0603_10_micro_henry_taiyo_yuden_lbmf1608t100k'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 1.6, 'width': 0.8, 'height': 0.8}
    assert [part['pins'][f'pin_{i}']['name'] for i in (1, 2)] == ['1', '2']
    assert 'package_drawing' not in part
