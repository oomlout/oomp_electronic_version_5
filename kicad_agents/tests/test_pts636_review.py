from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_pts636_series_does_not_invent_variant_geometry():
    key = 'electronic_switch_tactile_surface_mount_ck_pts636'
    part = {'pins': {'pin_1': {}}, 'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 6.0, 'width': 3.5}
    assert 'full ordering code' in part['dimension_reference']['notes']
    assert 'pins' not in part
    assert 'package_drawing' not in part


def test_pts636_unresolved_variant_disables_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'switch',
            'taxonomy_14': 'ck', 'taxonomy_15': 'pts636',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'ordering code' in part['kicad_review_blocked']
