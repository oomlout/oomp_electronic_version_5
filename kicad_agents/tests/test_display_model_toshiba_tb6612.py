"""Geometry checks for the draft Toshiba SSOP24 display model."""
import numpy as np

from kicad_agents.display_model_toshiba_tb6612 import build


def test_envelope_and_roles():
    groups, lower, upper, _ = build()
    assert set(groups) == {'coating', 'termination', 'pin_indicator'}
    vertices = np.asarray([v for g in groups.values() for v in g['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [7.6, 7.8, 1.301], atol=1e-6)


def test_pin_pitch_and_index_corner():
    groups, _, _, _ = build()
    pads = np.asarray(groups['termination']['vertices'])
    for n in range(12):
        centre = (n - 5.5) * .65
        assert np.any(np.isclose(pads[:, 1], centre - .11))
        assert np.any(np.isclose(pads[:, 1], centre + .11))
    marker = np.asarray(groups['pin_indicator']['vertices'])
    assert np.all(marker[:, 0] < 0) and np.all(marker[:, 1] > 0)
