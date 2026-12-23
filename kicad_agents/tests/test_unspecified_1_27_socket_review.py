from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_svg import add_svg_details
from working_oomp_populate_kicad import add_kicad_details


def test_unspecified_socket_does_not_inherit_three_pin_through_hole_geometry():
    key = 'electronic_connector_header_1_27_mm_pitch_surface_mount_10_pin_socket_header_female_5x2_1_27_mm_smd'
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'header',
            'taxonomy_4': '1_27_mm_pitch', 'taxonomy_5': 'surface_mount', 'taxonomy_6': '10_pin',
            'taxonomy_7': 'socket', 'taxonomy_15': 'header_female_5x2_1_27_mm_smd'}
    add_svg_details(part)
    unmatched_extras(extras_dict={key: part})
    add_svg_details(part)
    assert not any(k in part for k in ('dimensions_mm', 'header_dimensions_mm',
                                        'dimension_reference', 'pins', 'package_drawing'))


def test_unspecified_socket_blocks_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
            'taxonomy_15': 'header_female_5x2_1_27_mm_smd',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'order code' in part['kicad_review_blocked']
