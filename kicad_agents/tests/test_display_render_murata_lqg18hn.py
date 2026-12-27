import numpy as np
import pytest

from kicad_agents.display_render_murata_lqg18hn import add_orientation_mark


def test_0603_top_mark_sits_at_one_end_of_ceramic():
    groups = {'ceramic': {'vertices': [(-.5, -.37, .03), (.5, .37, .77)]},
              'termination': {'vertices': [(-.8, 0, 0), (.8, 0, .8)]}}
    marked = add_orientation_mark(groups, np.array([-.8, -.4, 0]), np.array([.8, .4, .8]))
    vertices = np.asarray(marked['pin_indicator']['vertices'])
    assert vertices[:, 0].min() == pytest.approx(-.49)
    assert vertices[:, 0].max() == pytest.approx(0.)
    assert np.allclose(vertices[:, 2], .7705)
    assert len(marked['pin_indicator']['triangles']) == 2
    assert 'pin_indicator' not in groups


def test_rejects_another_package_size():
    with pytest.raises(ValueError):
        add_orientation_mark({'ceramic': {'vertices': [(0, 0, 0)]}},
                             np.zeros(3), np.ones(3))
