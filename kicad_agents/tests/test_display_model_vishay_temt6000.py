"""Checks for draft Vishay optical-package display geometry."""
import numpy as np

from kicad_agents.display_model_vishay_temt6000 import build


def test_nominal_dimensions_and_material_roles():
    groups, lower, upper, _ = build()
    assert set(groups) == {'ceramic', 'coating', 'termination'}
    vertices = np.array([v for group in groups.values() for v in group['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [4., 2., 1.06], atol=1e-6)


def test_underneath_emitter_side_is_split():
    groups, _, _, _ = build()
    metal = np.array(groups['termination']['vertices'])
    lower = metal[metal[:, 2] < 0]
    emitter = lower[lower[:, 0] < 0]
    collector = lower[lower[:, 0] > 0]
    assert emitter[:, 1].min() < -.2 and emitter[:, 1].max() > .2
    assert not np.any(np.abs(emitter[:, 1]) < .19)
    assert collector[:, 1].min() < 0 and collector[:, 1].max() > 0
