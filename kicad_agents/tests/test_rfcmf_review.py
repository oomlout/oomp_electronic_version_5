from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_rfcmf_uses_walsin_catalog_dimensions_without_invented_lands():
    key = 'electronic_transformer_surface_mount_usb_coilcraft_rfcmf1220100m4t'
    part = {'pins': {'pin_1': {}}, 'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['manufacturer'] == 'Walsin Technology Corporation'
    assert part['part_number_manufacturer'] == 'RFCMF1220100M4T'
    assert part['dimensions_mm'] == {'length': 2.0, 'width': 1.2, 'height': 1.0}
    assert 'pins' not in part
    assert 'package_drawing' not in part


def test_rfcmf_disables_unverified_project_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'transformer',
            'taxonomy_14': 'coilcraft', 'taxonomy_15': 'rfcmf1220100m4t',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'Walsin' in part['kicad_review_blocked']
