"""Round LGA stencil and antenna clearance on the AW-CU488 module."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def module():
    return cad.recipe("electronic_module_wifi_bluetooth_azurewave_aw_cu488")


def test_azurewave_footprint():
    fp = cad.footprint(module())
    pads = sx.children(fp, "pad")
    assert len(pads) == 300
    lands = {p[1]: tuple(map(float, sx.child(p, "at")[1:])) for p in pads if p[1]}
    assert lands == {f"{row}{c+1}": (round(17.1-1.8*c, 2), round(8.1-1.8*r, 2))
                     for r, row in enumerate("ABCDEFGHJK") for c in range(15)}
    assert {tuple(map(float, sx.child(p, "at")[1:])) for p in pads if not p[1]} == set(lands.values())
    for p in pads:
        assert p[3] == "circle"
        assert list(map(float, sx.child(p, "size")[1:])) == [.75 if p[1] else .635]*2
        assert sx.child(p, "layers")[1:] == (["F.Cu", "F.Mask"] if p[1] else ["F.Paste"])
    zone, = sx.children(fp, "zone")
    assert sx.child(zone, "layers")[1:] == ["F.Cu", "B.Cu"]
    assert sx.child(sx.child(zone, "keepout"), "tracks")[1] == "not_allowed"


@pytest.mark.parametrize("settings", [
    {"round_lga_paste": value} for value in (None, -.1, 0, .76)
] + [{"smd_no_paste": ["A1"]}, {"front_copper_keepout": [-14, 0, 7, 18]},
     {"outer_copper_keepout": [0, 0, 4, 4]}, {"pads": [["A1", 17.1, 8.1, .75, .70]]}])
def test_reject_invalid_geometry(settings):
    spec = module()
    spec["footprint"].update(settings)
    with pytest.raises(ValueError):
        cad.footprint(spec)
