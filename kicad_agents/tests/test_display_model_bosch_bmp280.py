import numpy as np
from kicad_agents.display_model_bosch_bmp280 import build


def test_bmp280_envelope_contacts_and_vent():
    groups, lower, upper, _ = build()
    assert np.allclose(upper - lower, (2.5, 2.0, .955))
    assert set(groups) == {'coating', 'ceramic', 'termination', 'pin_indicator'}
    pad = np.asarray(groups['termination']['vertices'])
    assert set(np.round(pad[:, 0], 3)) == {-1.15, -.8, -.5, -.15, .15, .5, .8, 1.15}
    assert set(np.round(pad[:, 1], 3)) == {-.9, -.55, .55, .9}
    cap = np.asarray(groups['coating']['vertices'])
    radial = np.hypot(cap[:, 0] - .425, cap[:, 1] + .175)
    assert np.count_nonzero((abs(radial - .15) < .002) & (abs(cap[:, 2] - .95) < .002)) >= 8
    vent = np.asarray(groups['pin_indicator']['vertices'])
    assert vent[:, 0].min() > 0
    assert vent[:, 2].max() < .7


def test_bmp280_has_no_degenerate_triangles():
    groups, _, _, _ = build()
    for group in groups.values():
        points = np.asarray(group['vertices'])
        tris = points[np.asarray(group['triangles'])]
        areas = np.linalg.norm(np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0]), axis=1)
        assert np.all(areas > 1e-10)
