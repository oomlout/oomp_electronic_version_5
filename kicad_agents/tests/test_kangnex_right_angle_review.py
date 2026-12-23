import pytest

from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_kicad import add_kicad_details


@pytest.mark.parametrize('pitch,count,dimensions', [
    ('3_81_mm_pitch', 4, {'length': 16.12, 'width': 7.25, 'height': 9.20}),
    ('5_08_mm_pitch', 2, {'length': 12.06, 'width': 8.30, 'height': 12.20}),
])
def test_kangnex_dimensions_and_review_guard_survive_regeneration(pitch, count, dimensions):
    key = f'electronic_connector_terminal_block_{pitch}_right_angle_{count}_pin'
    part = {
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
        'taxonomy_3': 'terminal_block', 'taxonomy_4': pitch,
        'taxonomy_5': 'right_angle', 'taxonomy_6': f'{count}_pin',
        'dimensions_mm': {'length': 10, 'width': 5},
    }
    connector_extras(extras_dict={key: part})
    add_kicad_details(part)
    assert part['dimensions_mm'] == dimensions
    assert 'finished holes' in part['kicad_review_blocked']
