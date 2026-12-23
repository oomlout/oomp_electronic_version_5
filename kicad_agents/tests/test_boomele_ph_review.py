import pytest

from working_oomp_populate_kicad import add_kicad_details


@pytest.mark.parametrize('number', ['ph_2a', 'ph_3a', 'ph_4a', 'ph_5a', 'ph_6aw'])
def test_boomele_ph_requires_part_specific_orientation_and_fit(number):
    part = {
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'jst_ph',
        'taxonomy_14': 'boomele_boom_precision_elec', 'taxonomy_15': number,
        'kicad': {'allow_project_fallback': True},
    }
    add_kicad_details(part)
    assert 'pin-one orientation' in part['kicad_review_blocked']
    assert part['kicad']['allow_project_fallback'] is False


def test_guard_does_not_block_unrelated_ph_manufacturers():
    part = {
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'jst_ph',
        'taxonomy_14': 'jst', 'taxonomy_15': 'ph_2a',
    }
    add_kicad_details(part)
    assert not part.get('kicad_review_blocked')
