import numpy as np
import pytest

from kicad_agents.display_render_murata_lqg15hs import add_orientation_mark


def test_broad_mark_is_on_top_at_one_end_only():
    groups = {'ceramic': {'vertices': [(-.3, -.23, .02), (.3, .23, .48)]},
              'termination': {'vertices': [(-.5, 0, 0), (.5, 0, .5)]}}
    marked = add_orientation_mark(groups, np.array([-.5, -.25, 0]), np.array([.5, .25, .5]))
    vertices = np.asarray(marked['pin_indicator']['vertices'])
    assert len(marked['pin_indicator']['triangles']) == 2
    assert vertices[:, 0].min() < -.25 and vertices[:, 0].max() == 0
    assert np.allclose(vertices[:, 2], .4805)
    assert 'pin_indicator' not in groups


def test_unexpected_geometry_is_rejected():
    with pytest.raises(ValueError):
        add_orientation_mark({'ceramic': {'vertices': [(0, 0, 0)]}},
                             np.zeros(3), np.ones(3))
