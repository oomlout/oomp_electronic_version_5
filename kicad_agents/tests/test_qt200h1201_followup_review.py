from working_oomp_populate_display_extra import main as display_extras
from working_oomp_populate_kicad import add_kicad_details


def test_display_generator_exposes_polarity_discrepancy_without_guessing_lands():
    key = 'electronic_display_tft_2_inch_240_x_320_pixel_ips_spi_12_pin_szhtc_qt200h1201'
    part = {}
    display_extras(extras_dict={key: part})
    assert part['display_dimensions_mm']['fpc_pin_pitch'] == 0.8
    assert 'fpc_pad_width' not in part['display_dimensions_mm']
    assert 'fpc_pad_length' not in part['display_dimensions_mm']
    assert any('opposite order' in note for note in part['research_notes'])


def test_display_blocks_project_fallback_until_resolved():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'display',
            'taxonomy_14': 'szhtc', 'taxonomy_15': 'qt200h1201',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'polarity clarification' in part['kicad_review_blocked']
