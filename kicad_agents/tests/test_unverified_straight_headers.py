import pytest

from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_svg import add_svg_details


@pytest.mark.parametrize('pitch,positions,suffix', [
    ('2_mm_pitch', '40_pin', ''),
    ('2_mm_pitch', '40_pin', '_boomele_boom_precision_elec_2_0_1_40pfemale'),
    ('2_mm_pitch', 'dual_row_80_pin', ''),
    ('2_54_mm_pitch', 'dual_row_80_pin', ''),
])
def test_unverified_header_does_not_regain_unrelated_dimensions(pitch, positions, suffix):
    key = f'electronic_connector_header_{pitch}_through_hole_{positions}{suffix}'
    fields = ('dimensions_mm', 'header_dimensions_mm', 'connector_dimensions_mm', 'pins', 'package_drawing')
    part = {field: {'unverified': True} for field in fields}
    part.update(taxonomy_1='electronic', taxonomy_2='connector', taxonomy_3='header',
                taxonomy_4=pitch, taxonomy_5='through_hole', taxonomy_6=positions)
    connector_extras(extras_dict={key: part})
    add_svg_details(part)
    assert not any(field in part for field in fields)
    assert part['diagram_geometry_unverified'] is True
    assert 'unverified' in part['dimension_reference']['document']
