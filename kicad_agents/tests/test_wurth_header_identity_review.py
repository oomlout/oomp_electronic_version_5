from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_kicad import add_kicad_details


def test_unverified_wurth_geometry_does_not_regenerate():
    key = 'electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_6_pin_wurth_electronics_61030621121'
    part = {field: {'unverified': True} for field in
            ('dimensions_mm', 'connector_dimensions_mm', 'pins', 'package_drawing')}
    connector_extras(extras_dict={key: part})
    assert not any(field in part for field in
                   ('dimensions_mm', 'connector_dimensions_mm', 'pins', 'package_drawing'))
    assert 'conflict' in part['dimension_reference']['notes']


def test_wurth_header_blocks_project_fallback_until_reviewed():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
            'taxonomy_14': 'wurth_electronics', 'taxonomy_15': '61030621121',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'dimensions conflict' in part['kicad_review_blocked']
