"""Check the independent paste openings on the two rows of STA contacts."""
from collections import Counter

import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def connector():
    return cad.recipe("electronic_connector_poke_home_4_mm_pitch_surface_mount_2_pin_right_angle_sta_2062_2p")


@pytest.mark.parametrize("view,sign", [("top", 1), ("bottom", -1)])
def test_sta_pole_pairs_and_stencil(view, sign):
    spec = connector()
    spec["footprint"]["view"] = view
    pads = sx.children(cad.footprint(spec), "pad")
    assert Counter(p[1] for p in pads) == {"1": 2, "2": 2, "": 4}
    paste = set()
    for pad in pads:
        x, y = map(float, sx.child(pad, "at")[1:3])
        layers = sx.child(pad, "layers")[1:]
        if pad[1]:
            assert "F.Paste" not in layers
            assert y == {"1": -2, "2": 2}[pad[1]]
        else:
            assert layers == ["F.Paste"]
            paste.add((sign * x, y, *map(float, sx.child(pad, "size")[1:])))
    assert paste == {(x, y, w, 1.2) for y in (-2, 2) for x, w in [(-4.6, 4), (5.6, 1.8)]}


@pytest.mark.parametrize("shift", [-1.01, 1.01, float("nan"), True])
def test_reject_invalid_paste_shift(shift):
    spec = connector()
    spec["footprint"]["smd_paste_sizes"][0][4] = shift
    with pytest.raises(ValueError, match="X offset|finite millimetre"):
        cad.footprint(spec)
