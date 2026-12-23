import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('key,manufacturer,mpn,count,checks', [
    ('electronic_ic_driver_darlington_array_soic_16_toshiba_uln2003afwg', 'toshiba', 'uln2003afwg', 16,
     {1: 'I1', 7: 'I7', 8: 'GND', 9: 'COMMON', 10: 'O7', 16: 'O1'}),
    ('electronic_ic_driver_dual_peripheral_and_gate_driver_dip_8_texas_instruments_sn75451bp',
     'texas_instruments', 'sn75451bp', 8,
     {1: '1A', 3: '1Y', 4: 'GND', 5: '2Y', 7: '2B', 8: 'VCC'}),
    ('electronic_ic_driver_fluorescent_ballast_controller_dip_8_infineon_ir2520dpbf',
     'infineon', 'ir2520dpbf', 8,
     {1: 'VCC', 2: 'COM', 3: 'FMIN', 4: 'VCO', 5: 'LO', 6: 'VS', 7: 'HO', 8: 'VB'}),
])
def test_driver_pins_and_fallback_guard(key, manufacturer, mpn, count, checks):
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert len(part['pins']) == count
    assert {i: part['pins'][f'pin_{i}']['name'] for i in checks} == checks
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14=manufacturer,
                taxonomy_15=mpn, kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert 'Driver requires' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_ir2136_inaccessible_datasheet_cannot_enable_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic', 'taxonomy_14': 'infineon',
            'taxonomy_15': 'ir2136strpbf', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert 'Driver requires' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']
