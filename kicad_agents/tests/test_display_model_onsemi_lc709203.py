"""Geometry checks for the draft LC709203 WLCSP display model."""
import numpy as np
from kicad_agents.display_model_onsemi_lc709203 import build


def test_bounds_roles_and_grid():
    groups, lower, upper, _ = build()
    assert set(groups) == {'coating', 'termination', 'pin_indicator'}
    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    assert np.allclose(vertices.min(axis=0), lower, atol=1e-6)
    assert np.allclose(vertices.max(axis=0), upper, atol=1e-6)
    assert np.allclose(upper - lower, [1.76, 1.60, .451], atol=1e-6)
    balls = np.asarray(groups['termination']['vertices'])
    for x in (-.5, 0., .5):
        assert np.any(np.isclose(balls[:, 0], x, atol=.002))


def test_pin_one_is_upper_left():
    groups, _, _, _ = build()
    points = np.asarray(groups['pin_indicator']['vertices'])
    assert np.all(points[:, 0] < 0)
    assert np.all(points[:, 1] > 0)


def test_dispatch_only_accepts_exact_order():
    from pathlib import Path
    import pytest
    from kicad_agents.specialized_render_dispatch import _lc709203_args
    part = 'electronic_ic_power_management_battery_fuel_gauge_wlcsp_9_onsemi_lc709203fxe_01mh'
    assert _lc709203_args(part, Path('tmp')) == ['--output', 'tmp']
    with pytest.raises(ValueError):
        _lc709203_args('other', Path('tmp'))
