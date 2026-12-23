from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_svg import add_svg_details


def test_unidentified_usb_c_never_inherits_a_specific_connector():
    key = 'electronic_connector_usb_c_surface_mount_12_pin_usb_c_12_pin_generic'
    part = {
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'usb_c',
        'taxonomy_14': '', 'taxonomy_15': 'usb_c_12_pin_generic',
        'connector_dimensions_mm': {'shell_width': 8.94, 'contact_count': 16},
        'package_drawing': {'body': [8.94, 7.35]},
    }
    connector_extras(extras_dict={key: part})
    add_svg_details(part)
    add_kicad_details(part)
    assert part['dimensions_mm'] == {}
    assert 'connector_dimensions_mm' not in part
    assert 'package_drawing' not in part
    assert not part['kicad']['allow_project_fallback']
    assert 'exact manufacturer' in part['kicad_review_blocked']


def test_shou_metadata_replaces_inherited_hro_geometry():
    key = 'electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073'
    part = {
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'usb_c',
        'taxonomy_14': 'shou_han', 'taxonomy_15': 'type_c_16pin_2md_073',
        'connector_dimensions_mm': {'overall_height': 3.26, 'pcb_pad_length': 1.5},
    }
    connector_extras(extras_dict={key: part})
    add_svg_details(part)
    add_kicad_details(part)
    assert part['connector_dimensions_mm'] == {
        'shell_width': 8.94, 'body_depth': 7.35, 'overall_height': 3.16,
        'contact_count': 16, 'pcb_pad_count': 12, 'shell_mount_count': 4,
    }
    assert 'locating pegs' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_hro_defaults_do_not_claim_unverified_land_length():
    part = {'taxonomy_2': 'connector', 'taxonomy_3': 'usb_c',
            'taxonomy_14': 'korean_hroparts_elec', 'taxonomy_15': 'typec31m12'}
    add_svg_details(part)
    assert 'pcb_pad_length' not in part['connector_dimensions_mm']
