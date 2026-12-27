"""Geometry checks for the unregistered SMF05 display adapter."""
import numpy as np

from kicad_agents.display_render_smf05_microdot import add_microdot


def group(vertices):
    return {'vertices': vertices, 'normals': [(0, 0, 1)] * len(vertices), 'triangles': []}


def fixture():
    return {'coating': group([(0, 0, 1.1)]), 'termination': group([(0, 0, 0)]),
            'pin_indicator': group([(-.32, .69, 1.1)])}


def test_preserves_pin_one_and_adds_dot_below_code():
    original = fixture()
    result = add_microdot(original, np.array([-1.05, -1, 0]), np.array([1.05, 1, 1.1]))
    assert original['pin_indicator']['vertices'] == [(-.32, .69, 1.1)]
    assert result['pin_indicator']['vertices'][1] == (-.43, 0, 1.1005)
    assert len(result['pin_indicator']['triangles']) == 24


def test_rejects_wrong_package_orientation():
    wrong = fixture()
    wrong['pin_indicator'] = group([(.32, .69, 1.1)])
    try:
        add_microdot(wrong, np.array([-1.05, -1, 0]), np.array([1.05, 1, 1.1]))
    except ValueError as exc:
        assert 'orientation' in str(exc)
    else:
        raise AssertionError('Wrong pin-one orientation was accepted')
