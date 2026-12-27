import numpy as np

from kicad_agents.display_model_panasonic_amg8833 import build


def test_grid_eye_envelope_and_roles():
    groups, lower, upper, _ = build()
    assert np.allclose(upper - lower, (11.6, 8.0, 4.3))
    assert set(groups) == {'coating', 'ceramic', 'termination', 'pin_indicator'}
    assert all(group['triangles'] for group in groups.values())
    contacts = np.asarray(groups['termination']['vertices'])
    centres = np.unique(np.round(contacts[:, 0], 2))
    assert len(centres) == 14  # two edges for each of seven contacts per row
    assert contacts[:, 1].min() == -4 and contacts[:, 1].max() == 4


def test_lens_is_offset_to_right_of_package_centre():
    groups, _, _, _ = build()
    lens = np.asarray(groups['pin_indicator']['vertices'])
    assert np.allclose((lens[:, 0].min(), lens[:, 0].max()), (.71, 3.29))
    assert np.allclose((lens[:, 1].min(), lens[:, 1].max()), (-1.29, 1.29))
