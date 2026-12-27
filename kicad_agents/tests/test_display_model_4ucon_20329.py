"""Dimension and contact checks for the unregistered 20329 display model."""
import numpy as np
from kicad_agents.display_model_4ucon_20329 import build


def test_reference_envelope_and_material_groups():
    groups, lower, upper, _ = build()
    assert set(groups) == {'coating', 'ceramic', 'termination'}
    vertices = np.array([v for group in groups.values() for v in group['vertices']])
    np.testing.assert_allclose(vertices.min(axis=0), lower, atol=1e-6)
    np.testing.assert_allclose(vertices.max(axis=0), upper, atol=1e-6)
    np.testing.assert_allclose(upper - lower, [8.02, 5.4, 2.7], atol=1e-6)


def test_five_contact_strips_follow_drawing_pitch():
    groups, _, _, _ = build()
    vertices = np.array(groups['termination']['vertices'])
    underside = vertices[np.isclose(vertices[:, 2], 1.625)]
    edges = np.unique(np.round(underside[:, 0], 4))
    assert len(edges) == 10
    centers = (edges[::2] + edges[1::2]) / 2
    np.testing.assert_allclose(centers, [-1.3, -.65, 0., .65, 1.3], atol=1e-6)
    np.testing.assert_allclose(np.diff(centers), [.65] * 4, atol=1e-6)


def test_contacts_face_underside_of_raised_tongue():
    groups, _, _, _ = build()
    contacts = np.array(groups['termination']['vertices'])
    # Section A-A shows contacts under the raised tongue. This checks the
    # model's arrangement, not undocumented contact thickness or finish.
    strip_vertices = contacts[contacts[:, 2] > 1.0]
    np.testing.assert_allclose(strip_vertices[:, 2].min(), 1.625, atol=1e-6)
    np.testing.assert_allclose(strip_vertices[:, 2].max(), 1.66, atol=1e-6)
