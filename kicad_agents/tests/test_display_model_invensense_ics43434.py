"""Envelope and pin-one checks for the draft ICS-43434 display model."""
import numpy as np

from kicad_agents.display_model_invensense_ics43434 import build


def test_drawing_envelope_and_material_roles():
    groups, lower, upper, _ = build()
    assert set(groups) == {'ceramic', 'coating', 'termination', 'pin_indicator'}
    vertices = np.array([v for group in groups.values() for v in group['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [3.5, 2.65, .988], atol=1e-6)


def test_pin_one_is_upper_right_of_upright_marking():
    groups, _, _, _ = build()
    pin = np.array(groups['pin_indicator']['vertices'])
    assert pin[:, 0].min() > 0 and pin[:, 1].min() > 0
    assert pin[:, 2].min() >= .98
