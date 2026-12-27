from pathlib import Path

import numpy as np
import pytest

from kicad_agents.display_render_smf05_microdot import add_microdot
from kicad_agents.specialized_render_dispatch import _smf05_args


def test_dispatch_is_limited_to_reviewed_order():
    part = 'electronic_diode_tvs_array_sot_363_onsemi_smf05ct1g'
    assert _smf05_args(part, Path('stage')) == ['--output', 'stage']
    with pytest.raises(ValueError):
        _smf05_args('electronic_diode_tvs_array_sot_363_onsemi_smf12ct1g', Path('stage'))


def test_microdot_is_below_code_without_altering_original_index():
    def group(vertices):
        return {'vertices': vertices, 'normals': [(0, 0, 1)] * len(vertices), 'triangles': []}
    groups = {
        'coating': group([(0, 0, 1.1)]),
        'termination': group([(0, 0, 0)]),
        'pin_indicator': group([(-0.6, 0.5, 1.1)]),
    }
    result = add_microdot(groups, np.array([0., 0., 0.]), np.array([2.1, 2., 1.1]))
    vertices = result['pin_indicator']['vertices']
    assert vertices[0] == groups['pin_indicator']['vertices'][0]
    assert vertices[1] == pytest.approx((-0.43, 0, 1.1005))
    assert len(result['pin_indicator']['triangles']) == 24
    assert len(groups['pin_indicator']['vertices']) == 1
    with pytest.raises(ValueError):
        add_microdot(groups, np.array([0., 0., 0.]), np.array([3., 2., 1.1]))
