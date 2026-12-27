"""Drawing envelope and terminal orientation checks for the draft sensor model."""
import numpy as np

from kicad_agents.display_model_everlight_als_pt19 import build


def test_envelope_and_material_roles():
    groups, lower, upper, _ = build()
    assert set(groups) == {'ceramic', 'coating', 'termination', 'pin_indicator'}
    vertices = np.array([v for group in groups.values() for v in group['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [1.7, .8, .6], atol=1e-6)


def test_green_strips_are_both_ends_above_base():
    groups, _, _, _ = build()
    vertices = np.array(groups['pin_indicator']['vertices'])
    assert np.isclose(vertices[:, 0].min(), -.76)
    assert np.isclose(vertices[:, 0].max(), .76)
    assert np.isclose(vertices[:, 2].min(), .100)
    assert np.isclose(vertices[:, 2].max(), .102)
