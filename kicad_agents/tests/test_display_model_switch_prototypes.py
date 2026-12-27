"""Dimensions and terminal layout from the two manufacturers' drawings."""
import numpy as np

from kicad_agents import display_model_ck_ayz0202, display_model_panasonic_evqq2


def test_evqq2_actuator_and_four_terminal_regions():
    groups, lower, upper, _ = display_model_panasonic_evqq2.build()
    assert np.allclose(upper - lower, (6.6, 6.0, 2.5))
    assert set(groups) == {'coating', 'ceramic', 'termination', 'pin_indicator'}
    actuator = np.asarray(groups['pin_indicator']['vertices'])
    assert np.allclose(np.ptp(actuator[:, :2], axis=0), (3., 3.), atol=.01)
    assert np.isclose(actuator[:, 2].max(), 2.5)
    terminals = np.asarray(groups['termination']['vertices'])
    assert set(np.sign(terminals[:, 0])) == {-1, 1}
    assert set(np.sign(terminals[:, 1])) == {-1, 1}
    assert np.allclose((terminals[:, 1].min(), terminals[:, 1].max()), (-2.5, 2.5))


def test_ayz0202_terminal_pitch_actuator_and_mounting_pegs():
    groups, lower, upper, _ = display_model_ck_ayz0202.build()
    assert np.allclose(lower, (-3.6, -3., -.5))
    assert np.allclose(upper, (3.6, 3., 2.5))
    contacts = np.asarray(groups['termination']['vertices'])
    assert np.allclose(np.unique(np.round(contacts[:, 0], 2)),
                       (-2.75, -2.25, -.25, .25, 2.25, 2.75))
    assert np.allclose((contacts[:, 1].min(), contacts[:, 1].max()), (-3., 3.))
    actuator = np.asarray(groups['pin_indicator']['vertices'])
    assert np.allclose(np.ptp(actuator, axis=0), (1.5, 1.2, 1.15))
    assert np.isclose(actuator[:, 2].max(), 2.5)
