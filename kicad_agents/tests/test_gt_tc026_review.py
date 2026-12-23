from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_gt_tc026_body_and_contact_pairs_match_drawing():
    key = 'electronic_switch_tactile_through_hole_gt_tc026x_hxxx_lx'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 3.35, 'width': 3.35}
    assert [part['pins'][f'pin_{n}']['name'] for n in (1, 2, 3, 4)] == [
        'contact_A', 'contact_A', 'contact_B', 'contact_B']
    assert 'Surface-mount' in part['dimension_reference']['notes']
    assert 'package_drawing' not in part


def test_gt_tc026_legacy_through_hole_label_cannot_enable_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'switch',
            'taxonomy_4': 'through_hole', 'taxonomy_15': 'gt_tc026x_hxxx_lx',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'surface-mount' in part['kicad_review_blocked']
