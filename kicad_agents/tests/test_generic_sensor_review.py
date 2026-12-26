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
    if model == 'am312':
        assert part['kicad'] == {
            'symbol': 'OOMP_Custom:electronic_sensor_pir_3_pin_am312',
            'machine_solder': '', 'hand_solder': '', 'allow_project_fallback': False}
        assert 'logical connections' in part['kicad_assembly_note']
    else:
        assert part['kicad'] == {
            'symbol': 'OOMP_Custom:electronic_sensor_mq_6_pin',
            'machine_solder': '', 'hand_solder': '', 'allow_project_fallback': False}
        assert 'No MQ model selected' in part['kicad_assembly_note']
