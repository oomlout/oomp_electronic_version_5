import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('maker,mpn', [
    ('infineon_cypress_semicon', 'cy2308sxi_1'),
    ('microchip', 'atf16v8b_15pu'),
])
def test_unverified_clock_and_pld_cannot_use_project_fallback(maker, mpn):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': maker, 'taxonomy_15': mpn,
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'physical package clearances' in part['kicad_review_blocked']


def test_clock_and_pld_pinout_and_package_dimensions():
    clock = 'electronic_ic_clock_management_zero_delay_clock_buffer_soic_16_infineon_cypress_semicon_cy2308sxi_1'
    pld = 'electronic_ic_pld_eepld_16v8b_dip_20_microchip_atf16v8b_15pu'
    parts = {key: {'package_drawing': {'unverified': True}} for key in (clock, pld)}
    unmatched_extras(extras_dict=parts)
    assert [parts[clock]['pins'][f'pin_{i}']['name'] for i in range(1, 17)] == [
        'REF', 'CLKA1', 'CLKA2', 'VDD', 'GND', 'CLKB1', 'CLKB2', 'S2',
        'S1', 'CLKB3', 'CLKB4', 'GND', 'VDD', 'CLKA3', 'CLKA4', 'FBK']
    assert [parts[pld]['pins'][f'pin_{i}']['name'] for i in range(1, 21)] == [
        'I/CLK', 'I1', 'I2', 'I3', 'I4', 'I5', 'I6', 'I7', 'I8', 'GND',
        'I9/OE', 'I/O', 'I/O', 'I/O', 'I/O', 'I/O', 'I/O', 'I/O', 'I/O', 'VCC']
    assert parts[pld]['dimensions_mm'] == {'length': 26.162, 'width': 6.35, 'height': 5.334}
    assert all('package_drawing' not in part for part in parts.values())
