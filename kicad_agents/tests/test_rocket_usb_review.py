from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_project_usb_does_not_reintroduce_unverified_identity_and_geometry():
    key = 'electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb'
    part = {'manufacturer': 'RocketScream Electronics', 'part_number_manufacturer': 'MICRO-USB',
            'dimensions_mm': {'length': 9.15}, 'pins': {'pin_6': {}},
            'package_drawing': {'unverified': True}}
    connector_extras(extras_dict={key: part})
    unmatched_extras(extras_dict={key: part})
    for field in ('manufacturer', 'part_number_manufacturer', 'dimensions_mm', 'pins', 'package_drawing'):
        assert field not in part
    assert not part['kicad']['allow_project_fallback']


def test_project_usb_fallback_guard():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_14': 'rocketscream',
            'taxonomy_15': 'micro_usb', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'micro-USB' in part['kicad_review_blocked']
