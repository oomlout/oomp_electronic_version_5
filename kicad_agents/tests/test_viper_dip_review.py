import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


@pytest.mark.parametrize('number', ['viper12adipe', 'viper22adipe'])
def test_viper_dip_pinout_and_dimensions_survive_population(number):
    key = 'electronic_ic_power_management_offline_switching_converter_dip_8_stmicroelectronics_' + number
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{n}']['name'] for n in range(1, 9)] == [
        'SOURCE', 'SOURCE', 'FB', 'VDD', 'DRAIN', 'DRAIN', 'DRAIN', 'DRAIN',
    ]
    assert part['dimensions_mm'] == {'length': 9.27, 'width': 6.35}


@pytest.mark.parametrize('number', ['viper12adipe', 'viper22adipe'])
def test_viper_dip_guard_disables_fallback(number):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'stmicroelectronics', 'taxonomy_15': number,
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert 'formed-lead fit' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_other_st_dip_is_not_guarded():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'stmicroelectronics', 'taxonomy_15': 'other_part'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
