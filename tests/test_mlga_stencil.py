"""Infineon LG-MLGA-14-1 drawing, archived in queue/301_600/evidence/415."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def sensor():
    return cad.recipe("electronic_ic_sensor_gas_carbon_dioxide_lg_mlga_14_1_infineon_pasco2v01buma1")


@pytest.mark.parametrize("view,sign", [("top", 1), ("bottom", -1)])
def test_sensor_apertures_and_mask(view, sign):
    spec = sensor()
    spec["footprint"]["view"] = view
    pads = sx.children(cad.footprint(spec), "pad")
    assert len(pads) == 40
    openings = set()
    copper = set()
    for pad in pads:
        layers = sx.child(pad, "layers")[1:]
        if pad[1]:
            copper.add(pad[1])
            assert layers == ["F.Cu", "F.Mask"]
            assert float(sx.value(pad, "solder_mask_margin")) == .05
        else:
            assert layers == ["F.Paste"]
            x, y = map(float, sx.child(pad, "at")[1:])
            openings.add((sign*x, y, *map(float, sx.child(pad, "size")[1:])))
    assert copper == {str(i) for i in range(1, 15)}
    expected = {(x, y, 1.85 if abs(x) > 4 else 1.3, 1.5)
                for x in (-5.08, -2.54, 0, 2.54, 5.08) for y in (-4.95, 4.95)}
    expected.update((x, y, 1.1, 1.21) for x in (-3.305, -2.005) for y in (-2.95, -1.54))
    expected.update((x, y, 1.1, 1.21) for x in (-4.455, -3.155) for y in (1.54, 2.95))
    expected.update((x, y, 1.16, 1.16) for x in (2.87, 4.23) for y in (-3.095, -1.735, 1.735, 3.095))
    assert openings == expected


@pytest.mark.parametrize("error", ["outside", "overlap", "missing", "duplicate", "empty", "dry"])
def test_reject_bad_stencil(error):
    spec = sensor()
    fp = spec["footprint"]
    windows = fp["smd_paste_windows"]
    if error == "outside":
        windows[1][0][1] = 4.7
    elif error == "overlap":
        windows[11].append(windows[11][0])
    elif error == "missing":
        windows[99] = windows[1]
    elif error == "duplicate":
        fp["smd_defined"] = {1: {"inset": .05}}
    elif error == "empty":
        windows[1] = []
    else:
        fp["smd_no_paste"] = [1]
    with pytest.raises(ValueError):
        cad.footprint(spec)
