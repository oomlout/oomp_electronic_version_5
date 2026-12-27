"""Checks for the unregistered drawing-based AP63357 display model."""
import numpy as np

from kicad_agents.display_model_diodes_ap63357 import build


def test_package_envelope_and_roles():
    groups, lower, upper, _ = build()
    assert set(groups) == {'coating', 'termination', 'pin_indicator'}
    vertices = np.asarray([v for g in groups.values() for v in g['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [3, 2, .801], atol=1e-6)


def test_asymmetric_pads_and_index():
    groups, _, _, _ = build()
    indicator = np.asarray(groups['pin_indicator']['vertices'])
    assert np.all(indicator[:, 0] < 0) and np.all(indicator[:, 1] < 0)
    pads = np.asarray(groups['termination']['vertices'])
    assert all(np.any(np.isclose(pads[:, 0], x)) for x in (-1.5, .025, .275, .725, 1.175, 1.375))
    assert all(np.any(np.isclose(pads[:, 1], y)) for y in (-1, -.4, -.15, .15, .4, 1))
