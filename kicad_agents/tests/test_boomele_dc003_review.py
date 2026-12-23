from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_kicad import add_kicad_details


def test_dc003_preserves_listing_dimensions_without_assuming_layout():
    key = 'electronic_connector_dc_power_jack_through_hole_right_angle_boomele_boom_precision_elec_dc003_with_head_1_0'
    part = {field: {'unverified': True} for field in ('pins', 'package_drawing', 'connector_dimensions_mm')}
    connector_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 10.0, 'width': 6.3, 'height': 5.0}
    assert not any(field in part for field in ('pins', 'package_drawing', 'connector_dimensions_mm'))
    assert 'variant confirmation' in part['dimension_reference']['document']


def test_dc003_blocks_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
            'taxonomy_14': 'boomele_boom_precision_elec', 'taxonomy_15': 'dc003_with_head_1_0',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'DC-003A variant' in part['kicad_review_blocked']
