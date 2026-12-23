import pytest
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('kind,manufacturer,model', [
    ('photointerrupter', 'everlight', 'itr8105'),
    ('photointerrupter', 'everlight', 'itr8402_a'),
    ('sensor', 'liteon', 'ltr_507als_01'),
])
def test_unverified_optical_parts_cannot_use_project_fallback(kind, manufacturer, model):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': kind, 'taxonomy_14': manufacturer,
            'taxonomy_15': model, 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'manufacturer pinout' in part['kicad_review_blocked']


def test_ltr507_placeholder_package_drawing_is_not_emitted():
    key = 'electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert 'package_drawing' not in part
