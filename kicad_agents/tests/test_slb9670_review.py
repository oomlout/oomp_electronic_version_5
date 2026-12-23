from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_slb9670_removes_incorrect_package_illustration():
    key = 'electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670'
    part = {'pins': {'pin_1': {}}, 'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 5.0, 'width': 5.0, 'height': 0.9}
    assert '3.6 x 3.6' in part['dimension_reference']['notes']
    assert 'pins' not in part
    assert 'package_drawing' not in part


def test_slb9670_disables_unverified_project_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'infineon', 'taxonomy_15': 'slb9670',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert '3.6 mm' in part['kicad_review_blocked']


def test_slb9665_uses_qfn_evidence_and_removes_incorrect_drawing():
    key = 'electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665'
    part = {'pins': {'pin_1': {}}, 'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 5.0, 'width': 5.0, 'height': 0.9}
    assert '3.6 x 3.6' in part['dimension_reference']['notes']
    assert 'pins' not in part
    assert 'package_drawing' not in part


def test_slb9665_disables_fallback_and_identifies_incompatible_symbol():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'infineon', 'taxonomy_15': 'slb9665',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert '28-pin TSSOP' in part['kicad_review_blocked']
