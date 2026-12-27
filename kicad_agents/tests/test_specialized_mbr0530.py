from pathlib import Path

import pytest

from kicad_agents.specialized_render_dispatch import _mbr0530_args


def test_only_reviewed_mbr0530_is_allowed():
    part = 'electronic_diode_schottky_sod_123_onsemi_mbr0530t1g'
    assert _mbr0530_args(part, Path('stage')) == ['--output', 'stage']
    with pytest.raises(ValueError):
        _mbr0530_args('electronic_diode_schottky_sod_123_onsemi_mbr0520lt1g', Path('stage'))
