import pytest

from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_kicad import add_kicad_details


@pytest.mark.parametrize('pitch,length', [('2_54', '101.6'), ('2', '80')])
def test_unverified_right_angle_header_geometry_is_not_regenerated(pitch, length):
    key = f'electronic_connector_header_{pitch}_mm_pitch_through_hole_right_angle_dual_row_80_pin'
    part = {field: {'unverified': True} for field in
            ('dimensions_mm', 'connector_dimensions_mm', 'pins', 'package_drawing')}
    part.update(taxonomy_1='electronic', taxonomy_2='connector', taxonomy_3='header',
                taxonomy_4=f'{pitch}_mm_pitch', taxonomy_5='through_hole',
                taxonomy_6='right_angle_dual_row_80_pin')
    connector_extras(extras_dict={key: part})
    assert not any(field in part for field in
                   ('dimensions_mm', 'connector_dimensions_mm', 'pins', 'package_drawing'))
    assert length in part['dimension_reference']['notes']
    assert 'exact order' in part['dimension_reference']['notes']


@pytest.mark.parametrize('pitch', ['2_54', '2'])
def test_right_angle_header_blocks_fallback(pitch):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'header',
            'taxonomy_4': f'{pitch}_mm_pitch', 'taxonomy_5': 'through_hole',
            'taxonomy_6': 'right_angle_dual_row_80_pin',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'exact order drawing' in part['kicad_review_blocked']
