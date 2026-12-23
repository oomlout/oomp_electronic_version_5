import pytest

from working_oomp_populate_kicad import add_kicad_details


@pytest.mark.parametrize('count', [3, 5, 6])
def test_reviewed_xh_headers_remain_guarded(count):
    part = {
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
        'taxonomy_3': 'xh', 'taxonomy_4': '2_5_mm_pitch',
        'taxonomy_5': 'through_hole', 'taxonomy_6': f'{count}_pin',
    }
    add_kicad_details(part)
    assert 'finished-hole fit' in part['kicad_review_blocked']


def test_guard_does_not_apply_to_other_xh_position_counts():
    part = {
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
        'taxonomy_3': 'xh', 'taxonomy_4': '2_5_mm_pitch',
        'taxonomy_5': 'through_hole', 'taxonomy_6': '4_pin',
    }
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
