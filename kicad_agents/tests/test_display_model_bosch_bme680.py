import numpy as np
from kicad_agents.display_model_bosch_bme680 import build


def test_envelope_eight_pads_and_vent_match_bosch_drawing():
    groups, lower, upper, _ = build()
    assert np.allclose(upper - lower, (3., 3., .936))
    assert set(groups) == {'coating', 'ceramic', 'termination', 'pin_indicator'}
    pads = np.asarray(groups['termination']['vertices'])
    assert set(np.round(pads[:, 0], 3)) == {-1.4, -1.0, -.6, -.2, .2, .6, 1.0, 1.4}
    assert set(np.round(pads[:, 1], 3)) == {-1.4, -1.0, 1.0, 1.4}
    cap = np.asarray(groups['coating']['vertices'])
    radial = np.hypot(cap[:, 0] + .6, cap[:, 1] - .6)
    assert np.count_nonzero((abs(radial - .175) < .002) & (abs(cap[:, 2] - .93) < .002)) >= 8


def test_vent_and_pin_index_are_opposite_corners():
    groups, _, _, _ = build()
    points = np.asarray(groups['pin_indicator']['vertices'])
    assert points[:, 0].min() < -.75 and points[:, 1].max() > .75
    assert points[:, 0].max() > 1.05 and points[:, 1].min() < -1.05
    assert points[:, 2].min() < .7 and points[:, 2].max() > .93
