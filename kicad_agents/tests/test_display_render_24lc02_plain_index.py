import pytest

from kicad_agents.display_render_24lc02_plain_index import cover_index


def test_index_surface_is_merged_into_body_without_mutating_input():
    body = {'vertices': [(0, 0, 0)], 'normals': [(0, 0, 1)], 'triangles': []}
    dot = {'vertices': [(1, 0, 1), (1, 1, 1), (0, 1, 1)],
           'normals': [(0, 0, 1)] * 3, 'triangles': [(0, 1, 2)]}
    result = cover_index({'coating': body, 'pin_indicator': dot})
    assert 'pin_indicator' not in result
    assert result['coating']['triangles'] == [(1, 2, 3)]
    assert len(body['vertices']) == 1


def test_empty_index_is_rejected():
    with pytest.raises(ValueError, match='index surface'):
        cover_index({'pin_indicator': {'vertices': [], 'triangles': []}})
