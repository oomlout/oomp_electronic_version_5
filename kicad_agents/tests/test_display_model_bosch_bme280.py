import numpy as np
from kicad_agents.display_model_bosch_bme280 import build


def test_bme280_model_has_expected_envelope_and_eight_pads():
    groups, lower, upper, _ = build()
    assert np.allclose(upper - lower, (2.5, 2.5, .936))
    assert set(groups) == {'coating', 'ceramic', 'termination', 'pin_indicator'}
    pad_vertices = np.asarray(groups['termination']['vertices'])
    assert set(np.round(pad_vertices[:, 0], 3)) == {-1.15, -.8, -.5, -.15, .15, .5, .8, 1.15}
    assert set(np.round(pad_vertices[:, 1], 3)) == {-1.15, -.8, .8, 1.15}
    assert all(group['triangles'] for group in groups.values())
    cap = np.asarray(groups['coating']['vertices'])
    radial = np.hypot(cap[:, 0] + .625, cap[:, 1] - .012)
    assert np.count_nonzero((abs(radial - .15) < .002) & (abs(cap[:, 2] - .93) < .002)) >= 8


def test_bme280_index_and_vent_are_on_opposite_sides():
    groups, _, _, _ = build()
    points = np.asarray(groups['pin_indicator']['vertices'])
    assert points[:, 0].min() < -.7
    assert points[:, 0].max() > .8
    assert points[:, 2].min() < .7
    assert points[:, 2].max() > .93
