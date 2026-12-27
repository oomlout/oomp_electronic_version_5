"""Check draft MMC5983 dimensions, pads and index."""
import numpy as np
from kicad_agents.display_model_memsic_mmc5983 import build


def test_bounds_roles_and_contacts():
    groups, lower, upper, _ = build()
    assert set(groups) == {'coating', 'termination', 'pin_indicator'}
    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [3., 3., 1.001], atol=1e-6)
    pads = np.asarray(groups['termination']['vertices'])
    for coord in (-.75, -.25, .25, .75):
        assert np.any(np.isclose(pads[:, 0], coord - .125))


def test_index_top_right():
    groups, _, _, _ = build()
    dot = np.asarray(groups['pin_indicator']['vertices'])
    assert np.all(dot[:, 0] > 0)
    assert np.all(dot[:, 1] > 0)
