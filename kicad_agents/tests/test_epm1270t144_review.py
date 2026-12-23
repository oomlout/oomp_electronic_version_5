from working_oomp_populate_ic_extra import main as ic_extras
from working_oomp_populate_kicad import add_kicad_details


def test_epm1270_removes_fallback_body_and_unverified_drawing():
    key = 'electronic_ic_cpld_cpld_1270_macrocells_tqfp_144_intel_altera_epm1270t144c5n'
    part = {'dimensions_mm': {'length': 10, 'width': 5},
            'ic_dimensions_mm': {'unverified': True}, 'package_drawing': {'unverified': True}}
    ic_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 20.0, 'width': 20.0}
    assert 'ic_dimensions_mm' not in part and 'package_drawing' not in part
    assert 'Nominal' in part['dimension_reference']['notes']


def test_epm1270_blocks_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic', 'taxonomy_14': 'intel_altera',
            'taxonomy_15': 'epm1270t144c5n', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'bank map' in part['kicad_review_blocked']
