from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_kicad import add_kicad_details


def test_easyc_jst_identity_blocks_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
            'taxonomy_14': 'jst', 'taxonomy_15': 'sm04b_gh_tf',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'confirmed manufacturer identity' in part['kicad_review_blocked']


def test_easyc_generator_removes_unsupported_geometry():
    key = 'electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf'
    part = {k: {'unverified': True} for k in ('dimensions_mm', 'connector_dimensions_mm', 'pins', 'package_drawing')}
    connector_extras(extras_dict={key: part})
    assert not any(k in part for k in ('dimensions_mm', 'connector_dimensions_mm', 'pins', 'package_drawing'))
    assert 'not listed' in part['dimension_reference']['notes']
