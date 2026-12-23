from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_it_1109s_uses_its_own_drawing_and_contact_pairs():
    key = 'electronic_switch_tactile_surface_mount_switronic_it_1109s'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 4.5, 'width': 4.5, 'height': 3.8}
    assert [part['pins'][f'pin_{n}']['name'] for n in range(1, 5)] == [
        'contact_A', 'contact_A', 'contact_B', 'contact_B']
    assert 'package_drawing' not in part


def test_it_1109s_disables_unverified_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'switch', 'taxonomy_14': 'switronic',
            'taxonomy_15': 'it_1109s', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'IT-1109S' in part['kicad_review_blocked']
