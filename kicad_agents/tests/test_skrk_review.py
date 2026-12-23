from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_skrk_label_does_not_assign_candidate_dimensions_or_pins():
    key = 'electronic_switch_tactile_surface_mount_alps_alpine_skr_k'
    part = {'dimensions_mm': {'length': 3.9}, 'pins': {'pin_1': {}},
            'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert 'dimensions_mm' not in part
    assert 'pins' not in part
    assert 'package_drawing' not in part


def test_skrk_identity_guard_disables_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'switch',
            'taxonomy_14': 'alps_alpine', 'taxonomy_15': 'skr_k',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'physical switch manufacturer' in part['kicad_review_blocked']
