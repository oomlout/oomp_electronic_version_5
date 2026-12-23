from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


def test_cc1020_cannot_use_unverified_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'cc1020rssr',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'exposed-pad' in part['kicad_review_blocked']


def test_cc1020_generator_records_numbered_pins_and_ground_pad():
    key = 'electronic_ic_rf_sub_ghz_rf_transceiver_qfn_32_ep_texas_instruments_cc1020rssr'
    part = {'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 34)] == [
        'PCLK', 'PDI', 'PDO', 'DGND', 'DVDD', 'DGND', 'DCLK', 'DIO', 'LOCK',
        'XOSC_Q1', 'XOSC_Q2', 'AVDD', 'AVDD', 'LNA_EN', 'PA_EN', 'AVDD',
        'R_BIAS', 'AVDD', 'RF_IN', 'AVDD', 'RF_OUT', 'AVDD', 'AVDD', 'VC',
        'AGND', 'AD_REF', 'AVDD', 'CHP_OUT', 'AVDD', 'DGND', 'DVDD', 'PSEL', 'AGND']
    assert part['pins']['pin_26']['type'] == 'power'
    assert part['pins']['pin_33']['type'] == 'gnd'
    assert part['dimensions_mm'] == {'length': 7.0, 'width': 7.0, 'height': 0.9}
    assert 'package_drawing' not in part
