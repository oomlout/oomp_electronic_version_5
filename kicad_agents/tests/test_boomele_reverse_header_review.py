from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_kicad import add_kicad_details


def test_reverse_header_discards_wrong_pitch_geometry():
    key = 'electronic_connector_header_2_mm_pitch_through_hole_right_angle_40_pin'
    fields = ('dimensions_mm', 'header_dimensions_mm', 'connector_dimensions_mm', 'pins', 'package_drawing')
    part = {field: {'unverified': True} for field in fields}
    part.update(taxonomy_1='electronic', taxonomy_2='connector', taxonomy_3='header',
                taxonomy_4='2_mm_pitch', taxonomy_5='through_hole', taxonomy_6='right_angle_40_pin')
    connector_extras(extras_dict={key: part})
    assert not any(field in part for field in fields)
    assert 'unverified' in part['dimension_reference']['notes']


def test_reverse_header_blocks_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'header',
            'taxonomy_4': '2_mm_pitch', 'taxonomy_5': 'through_hole',
            'taxonomy_6': 'right_angle_40_pin', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'reverse-bent' in part['kicad_review_blocked']
