"""Checks for the unregistered ENS160 display draft."""
import numpy as np

from kicad_agents.display_model_sciosense_ens160 import build


def test_envelope_roles_and_grid():
    groups, lower, upper, _ = build()
    assert set(groups) == {'ceramic', 'coating', 'termination', 'pin_indicator'}
    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [3, 3, .836], atol=1e-6)
    pads = np.asarray(groups['termination']['vertices'])
    assert all(np.any(np.isclose(pads[:, 0], x)) for x in (-1.4, -.7, -.35, .35, .7, 1.4))


def test_vent_and_index_are_in_same_corner():
    groups, _, _, _ = build()
    vertices = np.asarray(groups['pin_indicator']['vertices'])
    assert np.all(vertices[:, 0] < 0)
    assert np.all(vertices[:, 1] > 0)
