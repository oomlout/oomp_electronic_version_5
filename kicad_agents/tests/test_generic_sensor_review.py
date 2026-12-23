import pytest

from working_oomp_populate_kicad import add_kicad_details


@pytest.mark.parametrize('family,count,model', [
    ('mq', '6_pin', ''),
    ('pir', '3_pin', 'am312'),
])
def test_generic_sensor_cannot_use_project_fallback(family, count, model):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'sensor',
            'taxonomy_3': family, 'taxonomy_4': count, 'taxonomy_14': '',
            'taxonomy_15': model, 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert part['kicad']['allow_project_fallback'] is False
    assert 'exact manufacturer' in part['kicad_review_blocked']
