from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_skrpace010_keeps_manufacturer_contact_pairs():
    key = 'electronic_switch_tactile_surface_mount_alps_alpine_skrpace010'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 4.2, 'width': 3.2, 'height': 2.5}
    assert [part['pins'][f'pin_{n}']['name'] for n in range(1, 5)] == [
        'contact_A', 'contact_A', 'contact_B', 'contact_B']
    assert 'package_drawing' not in part


def test_skrpace010_blocks_unverified_clearance():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'switch', 'taxonomy_14': 'alps_alpine',
            'taxonomy_15': 'skrpace010', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'body-to-silk' in part['kicad_review_blocked']
