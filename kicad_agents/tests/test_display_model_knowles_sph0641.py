"""Draft microphone envelope and projected pin-one alignment."""
import numpy as np

from kicad_agents.display_model_knowles_sph0641 import build


def test_envelope_and_roles():
    groups, lower, upper, _ = build()
    assert set(groups) == {'ceramic', 'coating', 'termination', 'pin_indicator'}
    vertices = np.array([v for group in groups.values() for v in group['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [3.5, 2.65, .988], atol=1e-6)


def test_index_projects_over_the_pin_end():
    groups, _, _, _ = build()
    index = np.array(groups['pin_indicator']['vertices'])
    assert index[:, 0].max() < 0 and index[:, 1].max() < 0
    pads = np.array(groups['termination']['vertices'])
    assert np.any((pads[:, 0] < -1.0) & (pads[:, 1] < -.4) & (pads[:, 2] < 0))
