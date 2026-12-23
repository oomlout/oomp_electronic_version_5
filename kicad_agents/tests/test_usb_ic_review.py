import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize(('vendor', 'number'), [
    ('wch', 'ch343g'), ('wch', 'ch343p'), ('corechips', 'sl21a'),
])
def test_usb_ic_requires_package_and_pin_review(vendor, number):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': vendor, 'taxonomy_15': number,
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert 'numbered pin mapping' in part['kicad_review_blocked']
    assert part['kicad']['allow_project_fallback'] is False


def test_ch343g_pin_names_survive_extra_population():
    key = 'electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch343g'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 17)] == [
        'GND', 'TXD', 'RXD', 'V3', 'UD+', 'UD-', 'VBUS', 'ACT#',
        'DCD#', 'DTR#/TNOW', 'RTS#', 'DSR#', 'CTS#', 'RI#', 'VIO', 'VDD5',
    ]
    assert part['dimensions_mm'] == {'length': 10.0, 'width': 3.9}


def test_other_wch_is_not_covered_by_usb_ic_guard():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'wch', 'taxonomy_15': 'different_part'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
