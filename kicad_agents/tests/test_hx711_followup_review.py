from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


def test_hx711_unverified_package_cannot_use_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'avia_semiconductor', 'taxonomy_15': 'hx711',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'maximum body clearance' in part['kicad_review_blocked']


def test_hx711_generator_records_manufacturer_pinout():
    key = 'electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 17)] == [
        'VSUP', 'BASE', 'AVDD', 'VFB', 'AGND', 'VBG', 'INA-', 'INA+',
        'INB-', 'INB+', 'PD_SCK', 'DOUT', 'XO', 'XI', 'RATE', 'DVDD']
    assert part['pins']['pin_1']['type'] == 'power'
    assert part['pins']['pin_5']['type'] == 'gnd'
    assert part['dimensions_mm'] == {'length': 9.9, 'width': 3.9, 'height': 1.6}
    assert 'package_drawing' not in part
