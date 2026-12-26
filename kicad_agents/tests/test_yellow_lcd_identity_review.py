from working_oomp_populate_display_extra import main as display_extras
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_lcsc_extra import main as lcsc_extras


def test_discrete_led_is_not_assigned_to_lcd():
    key = 'electronic_display_lcd_character_16_by_2_backlight_yellow'
    part = {'taxonomy_2': 'display'}
    lcsc_extras(extras_dict={key: part})
    assert 'part_number_lcsc' not in part
    assert part['lcsc_research_status'] == 'rejected'


def test_unverified_lcd_identity_and_geometry_are_removed():
    key = 'electronic_display_lcd_character_16_by_2_backlight_yellow'
    part = {'manufacturer': 'XINGLIGHT', 'part_number_manufacturer': 'XL-1608UYC-06',
            'part_number_lcsc': 'C965802', 'dimensions_mm': {'length': 80},
            'pins': {'pin_1': 'assumed'}, 'kicad': {'symbol': 'Display_Character:LCD-016N002L'}}
    display_extras(extras_dict={key: part})
    assert not any(k in part for k in ('manufacturer', 'part_number_manufacturer',
                                      'part_number_lcsc', 'dimensions_mm', 'pins'))
    assert 'symbol' not in part['kicad']


def test_unknown_lcd_allows_only_a_logical_parallel_symbol():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'display', 'taxonomy_3': 'lcd',
            'taxonomy_4': 'character', 'taxonomy_5': '16_by_2', 'taxonomy_6': 'backlight_yellow',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert part['kicad']['symbol'] == 'OOMP_Custom:electronic_display_lcd_character_16_by_2_backlight_yellow'
    assert not part['kicad']['machine_solder']
    assert not part['kicad']['hand_solder']
    assert 'No module selected' in part['kicad_assembly_note']
    assert 'pin order' in part['kicad_assembly_note']
