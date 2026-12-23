from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_hyg9605b_removes_unsupported_geometry_and_pin_numbers():
    key = 'electronic_buzzer_surface_mount_hydz_hyg9605b'
    part = {'pins': {'pin_1': {'number': '1'}}, 'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 9.6, 'width': 9.6, 'height': 5.0}
    assert 'pins' not in part
    assert 'package_drawing' not in part
    assert 'opposing' in part['dimension_reference']['notes'].lower()


def test_hyg9605b_disables_unverified_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'buzzer', 'taxonomy_14': 'hydz',
            'taxonomy_15': 'hyg9605b', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'HYG-9605B' in part['kicad_review_blocked']
