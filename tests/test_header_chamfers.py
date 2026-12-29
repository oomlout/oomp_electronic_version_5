"""Molex 713080000-SD detail B, clearance for both pegs."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def header():
    return cad.recipe("electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_6_pin_with_posts_molex_71308_6106")


@pytest.mark.parametrize("reverse", [False, True])
def test_both_peg_clearances(reverse):
    spec = header()
    if reverse:
        spec["footprint"]["pads"].reverse()
    pads = sx.children(cad.footprint(spec), "pad")
    assert len(pads) == 8
    for pad in pads:
        if not pad[1]:
            assert str(pad[2]) == "np_thru_hole"
            continue
        assert float(sx.child(pad, "chamfer_ratio")[1]) == .5
        x, y = map(float, sx.child(pad, "at")[1:])
        row = "top" if y > 0 else "bottom"
        sides = ["left", "right"] if x == 0 else ["left" if x > 0 else "right"]
        assert sx.child(pad, "chamfer")[1:] == [f"{row}_{s}" for s in sides]
        assert "F.Paste" in sx.child(pad, "layers")


@pytest.mark.parametrize("params", [
    [.635, "top_left"], [.3, "top_right"], [.64, "top_right"],
    [.635, "top_right", "top_right"], [.635, "left"], [-.1, "top_right"],
])
def test_reject_incorrect_peg_relief(params):
    spec = header()
    spec["footprint"]["smd_chamfers"][1] = params
    with pytest.raises(ValueError, match="overlapping|chamfer"):
        cad.footprint(spec)
