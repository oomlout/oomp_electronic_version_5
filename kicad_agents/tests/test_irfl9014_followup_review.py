from working_oomp_populate_transistor_extra import main as transistor_extras
from working_oomp_populate_kicad import add_kicad_details


def test_irfl9014_generator_records_datasheet_pinout_and_limits():
    key = 'electronic_transistor_sot_223_mosfet_p_channel_enhancement_mode_60_volt_1_8_amp_vishay_intertech_irfl9014trpbf'
    part = {'dimensions_mm': {'length': 10, 'width': 5}, 'package_drawing': {'unverified': True}}
    transistor_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{n}']['name'] for n in range(1, 4)] == ['G', 'D', 'S']
    assert part['transistor_dimensions_mm']['body_length_maximum'] == 6.70
    assert 'shares electrical pin 2' in part['dimension_reference']['notes']
    assert 'dimensions_mm' not in part and 'package_drawing' not in part


def test_irfl9014_disables_fallback_before_review():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'transistor',
            'taxonomy_14': 'vishay_intertech', 'taxonomy_15': 'irfl9014trpbf',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'drain-tab mapping' in part['kicad_review_blocked']
