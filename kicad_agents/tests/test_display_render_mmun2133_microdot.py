import pytest

from kicad_agents.display_render_mmun2133_microdot import replace_index


def groups(dot):
    return {'pin_indicator': {'vertices': dot, 'normals': [(0, 0, 1)], 'triangles': []},
            'coating': {'vertices': [(-.7, -1.5, .1), (.7, 1.5, 1.2)],
                        'normals': [(0, 0, 1)] * 2, 'triangles': []}}


def test_microdot_replaces_index_on_reviewed_side():
    source = groups([(-.43, 1.23, 1.2)])
    result = replace_index(source, [-1.25, -1.5, 0], [1.25, 1.5, 1.2])
    assert source['pin_indicator']['vertices'] == [(-.43, 1.23, 1.2)]
    assert result['pin_indicator']['vertices'][0] == (-.48, 0, 1.2005)
    assert len(result['pin_indicator']['triangles']) == 24
    assert result['coating']['vertices'][-1] == (-.43, 1.23, 1.2)


def test_rejects_unexpected_original_index():
    with pytest.raises(ValueError, match='orientation'):
        replace_index(groups([(.43, -1.23, 1.2)]), [-1.25, -1.5, 0], [1.25, 1.5, 1.2])
