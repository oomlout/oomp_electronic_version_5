"""Mixed rectangular and circular SMD lands on SkyTraq Venus638FLPx-L."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def venus():
    return cad.recipe("electronic_module_gps_skytraq_venus638flpx_l")


def test_venus_land_numbering_and_shapes():
    pads = sx.children(cad.footprint(venus()), "pad")
    assert len(pads) == 69
    for pad in pads:
        assert sx.child(pad, "layers")[1:] == ["F.Cu", "F.Mask", "F.Paste"]
    edge = {int(p[1]): tuple(map(float, sx.child(p, "at")[1:])) for p in pads if p[3] == "rect"}
    assert set(edge) == set(range(1, 45))
    assert [edge[i] for i in (1, 12, 23, 34)] == [(-4.9, -4.), (-4., 4.9), (4.9, 4.), (4., -4.9)]
    circles = {int(p[1]): tuple(map(float, sx.child(p, "at")[1:] + sx.child(p, "size")[1:]))
               for p in pads if p[3] == "circle"}
    assert circles == {45 + 5*x + y: (1.5*x-3, 1.5*y-3, .6, .6)
                       for x in range(5) for y in range(5)}


@pytest.mark.parametrize("change", ["unequal", "radius", "unknown"])
def test_bad_circle_rejected(change):
    spec = venus()
    inner = spec["footprint"]["pads"][-1]
    if change == "unequal":
        inner[3] = .58
    elif change == "radius":
        spec["footprint"]["smd_corner_radius"] = .04
    else:
        inner[-1] = "arc"
    with pytest.raises(ValueError, match="Circular SMD|Expected oval"):
        cad.footprint(spec)
