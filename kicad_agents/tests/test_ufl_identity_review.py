from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_ufl_identity_guard_prevents_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
            'taxonomy_14': 'i_pex', 'taxonomy_15': 'u_fl_r_smt_1',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'confirmed manufacturer' in part['kicad_review_blocked']


def test_ufl_source_does_not_regenerate_unverified_geometry():
    key = 'electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1'
    part = {field: {'unverified': True} for field in ('dimensions_mm', 'pins', 'package_drawing')}
    unmatched_extras(extras_dict={key: part})
    assert not any(field in part for field in ('dimensions_mm', 'pins', 'package_drawing'))
    assert 'candidate only' in part['dimension_reference']['notes']
