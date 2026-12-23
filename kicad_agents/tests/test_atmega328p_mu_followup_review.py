from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


def test_atmega328p_mu_exposed_ground_requires_review():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'microchip', 'taxonomy_15': 'atmega328p_mu',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'exposed-pad grounding' in part['kicad_review_blocked']


def test_atmega328p_mu_manufacturer_pins_replace_placeholder():
    key = 'electronic_ic_microcontroller_8_bit_avr_qfn_32_5_mm_x_5_mm_microchip_atmega328p_mu'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 34)] == [
        'PD3', 'PD4', 'GND', 'VCC', 'GND', 'VCC', 'PB6', 'PB7', 'PD5',
        'PD6', 'PD7', 'PB0', 'PB1', 'PB2', 'PB3', 'PB4', 'PB5', 'AVCC',
        'ADC6', 'AREF', 'GND', 'ADC7', 'PC0', 'PC1', 'PC2', 'PC3', 'PC4',
        'PC5', 'PC6/RESET', 'PD0', 'PD1', 'PD2', 'GND']
    assert part['pins']['pin_33']['type'] == 'gnd'
    assert part['dimensions_mm'] == {'length': 5.0, 'width': 5.0, 'height': 0.9}
    assert 'package_drawing' not in part
