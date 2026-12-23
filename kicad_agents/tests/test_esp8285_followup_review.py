from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


def test_esp8285_cannot_use_unverified_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'espressif', 'taxonomy_15': 'esp8285h16',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'exposed-pad' in part['kicad_review_blocked']


def test_esp8285_records_32_leads_and_exposed_ground():
    key = 'electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 34)] == [
        'VDDA', 'LNA', 'VDD3P3', 'VDD3P3', 'VDD_RTC', 'TOUT', 'CHIP_EN',
        'XPD_DCDC', 'MTMS', 'MTDI', 'VDDPST', 'MTCK', 'MTDO', 'GPIO2',
        'GPIO0', 'GPIO4', 'VDDPST', 'SDIO_DATA_2', 'SDIO_DATA_3', 'SDIO_CMD',
        'SDIO_CLK', 'SDIO_DATA_0', 'SDIO_DATA_1', 'GPIO5', 'U0RXD', 'U0TXD',
        'XTAL_OUT', 'XTAL_IN', 'VDDD', 'VDDA', 'RES12K', 'EXT_RSTB', 'GND']
    assert part['pins']['pin_5']['type'] == 'no_connect'
    assert part['pins']['pin_33']['type'] == 'gnd'
    assert part['dimensions_mm'] == {'length': 5.0, 'width': 5.0, 'height': 0.85}
    assert 'package_drawing' not in part
