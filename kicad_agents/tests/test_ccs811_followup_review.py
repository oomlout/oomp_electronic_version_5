from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


def test_ccs811_unverified_footprint_cannot_use_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'sensor',
            'taxonomy_14': 'ams', 'taxonomy_15': 'ccs811b_jopr',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert part['kicad']['allow_project_fallback'] is False
    assert '20-pin taxonomy is incorrect' in part['kicad_review_blocked']


def test_ccs811_generator_corrects_legacy_package_and_pinout():
    key = 'electronic_sensor_air_quality_lga_20_ams_ccs811b_jopr'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 12)] == [
        'ADDR', 'nRESET', 'nINT', 'PWM', 'Sense', 'VDD',
        'nWAKE', 'AUX', 'SDA', 'SCL', 'GND']
    assert len(part['pins']) == 11
    assert part['pins']['pin_11']['type'] == 'gnd'
    assert part['dimensions_mm'] == {'length': 4.0, 'width': 2.7, 'height': 1.1}
    assert 'package_drawing' not in part
