import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('vendor,number', [
    ('allegro', 'acs712'),
    ('silicon_labs', 'si7211_b_00_iv'),
    ('silicon_labs', 'si7201_b_06_iv'),
])
def test_hall_sensor_fallback_requires_review(vendor, number):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': vendor, 'taxonomy_15': number,
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert 'Hall sensor' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_acs712_current_and_signal_pins():
    part = {}
    key = 'electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712'
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 9)] == [
        'IP_PLUS', 'IP_PLUS', 'IP_MINUS', 'IP_MINUS', 'GND', 'FILTER', 'VIOUT', 'VCC'
    ]
