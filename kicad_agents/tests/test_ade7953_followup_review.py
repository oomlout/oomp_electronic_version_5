from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


def test_ade7953_unverified_lfcsp_cannot_use_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'analog_devices', 'taxonomy_15': 'ade7953acpz',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert part['kicad']['allow_project_fallback'] is False
    assert 'CP-28-10' in part['kicad_review_blocked']


def test_ade7953_generator_records_leads_and_grounded_exposed_pad():
    key = 'electronic_ic_power_meter_energy_metering_qfn_28_analog_devices_ade7953acpz'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 30)] == [
        'ZX', 'nRESET', 'VINTD', 'DGND', 'IAP', 'IAN', 'PULL_HIGH', 'PULL_HIGH',
        'IBP', 'IBN', 'VN', 'VP', 'REF', 'PULL_LOW', 'VINTA', 'AGND', 'VDD',
        'CLKIN', 'CLKOUT', 'nREVP', 'ZX_I', 'nIRQ', 'CF1', 'CF2', 'SCLK',
        'MISO/SDA/TX', 'MOSI/SCL/RX', 'nCS', 'GND']
    assert part['pins']['pin_29']['type'] == 'gnd'
    assert part['dimensions_mm'] == {'length': 5.0, 'width': 5.0, 'height': 0.8}
    assert 'package_drawing' not in part
