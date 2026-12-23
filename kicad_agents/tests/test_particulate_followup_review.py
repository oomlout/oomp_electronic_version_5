from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


def test_bmv080_unverified_connector_cannot_use_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'sensor',
            'taxonomy_14': 'bosch', 'taxonomy_15': 'bmv080',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert part['kicad']['allow_project_fallback'] is False
    assert 'sensor-to-connector pin mapping' in part['kicad_review_blocked']


def test_bmv080_generator_preserves_sensor_pinout_without_guessing_connector():
    key = 'electronic_sensor_particulate_matter_module_bosch_bmv080'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    pins = part['pins']
    assert [pins[f'pin_{i}']['name'] for i in range(1, 14)] == [
        'VDDL', 'VSSA', 'VDDA', 'CSB', 'MOSI', 'SCK', 'PS',
        'VDDIO', 'VSSD', 'VDDD', 'MISO', 'IRQ', 'NC']
    assert pins['pin_8']['type'] == 'power'
    assert pins['pin_13']['type'] == 'no_connect'
    assert part['dimensions_mm'] == {'length': 20.0, 'width': 5.5, 'height': 3.005}
    assert 'package_drawing' not in part
