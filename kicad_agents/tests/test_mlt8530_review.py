from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_mlt8530_preserves_supplier_identity_and_drawing_polarity():
    key = 'electronic_buzzer_surface_mount_mu_rata_mlt_8530'
    part = {'pins': {'pin_1': {}}, 'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['manufacturer'] == 'Jiangsu Huaneng Elec'
    assert part['part_number_manufacturer'] == 'MLT-8530'
    assert part['part_number_jlcpcb'] == part['part_number_lcsc'] == 'C94599'
    assert part['dimensions_mm'] == {'length': 8.5, 'width': 8.5, 'height': 3.0}
    assert [(pin['number'], pin['name']) for pin in part['pins'].values()] == [('1', '+'), ('2', '-')]
    assert 'package_drawing' not in part


def test_mlt8530_disables_unverified_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'buzzer', 'taxonomy_14': 'mu_rata',
            'taxonomy_15': 'mlt_8530', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'MLT-8530' in part['kicad_review_blocked']
