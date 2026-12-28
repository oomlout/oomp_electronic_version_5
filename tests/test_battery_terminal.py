"""The positive terminal extends beyond the square anchor in the Eagle pad list."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def battery():
    return cad.recipe("electronic_battery_coin_cell_4_8_mm_seiko_instruments_ms421r_iv03e")


@pytest.mark.parametrize("view,sign", [("top", 1), ("bottom", -1)])
def test_tab_includes_copper_mask_and_paste(view, sign):
    spec = battery()
    spec["footprint"]["view"] = view
    positive, negative = sx.children(cad.footprint(spec), "pad")
    assert positive[1:4] == ["1", "smd", "custom"]
    assert negative[1:4] == ["2", "smd", "rect"]
    assert set(sx.child(positive, "layers")[1:]) == {"F.Cu", "F.Mask", "F.Paste"}
    x, y = map(float, sx.child(positive, "at")[1:3])
    poly = sx.child(sx.child(positive, "primitives"), "gr_poly")
    vertices = sx.children(sx.child(poly, "pts"), "xy")
    assert {(round(sign*(x+float(u)), 4), round(y+float(v), 4)) for _, u, v in vertices} == {
        (2.68, -2.68), (.28, -2.68), (2.68, -.28)
    }


@pytest.mark.parametrize("tri", [[0, 0, 0, 0], [2.68, -2.68, -1, 1], [2.68, -2.68, -3, 6]])
def test_reject_invalid_triangle(tri):
    spec = battery()
    spec["footprint"]["smd_triangles"] = {1: tri}
    with pytest.raises(ValueError, match="triangle|Triangle|overlapping pad bounds"):
        cad.footprint(spec)
