"""Geometry checks for the unregistered Bosch BMP085 display draft."""
import numpy as np

from kicad_agents.display_model_bosch_bmp085 import build


def test_draft_has_expected_roles_and_envelope():
    groups, lower, upper, _ = build()
    assert set(groups) == {'ceramic', 'coating', 'termination', 'pin_indicator'}
    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [5.0, 5.0, 1.206], atol=1e-6)


def test_pin_indicator_and_vent_are_present():
    groups, _, _, _ = build()
    vertices = np.asarray(groups['pin_indicator']['vertices'])
    assert np.any(np.isclose(vertices[:, 2], 1.201))
    assert np.any(np.isclose(vertices[:, 2], .901))


def test_pad_eight_has_extended_angled_end():
    groups, _, _, _ = build()
    vertices = np.asarray(groups['termination']['vertices'])
    assert np.any(np.all(np.isclose(vertices[:, :2], [.3, .42]), axis=1))
    assert np.any(np.all(np.isclose(vertices[:, :2], [-.3, .7664]), axis=1))
