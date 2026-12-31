"""A MEMS sound inlet must remain clear of both copper and stencil paste."""
import math

import pytest

from kicad_agents import cad_custom as cad, kicad_sexpr as sx


def microphone(**changes):
    port = dict(ground=3, x=0, y=.71, hole=.7, inner=1.025, outer=1.625, paste_gap=.20)
    port.update(changes)
    data = dict(body=[0, 0, 2.65, 3.5], margin=.25, view="top", acoustic_port=port,
                pads=[[1, -.8175, -.5415, .685, .523], [6, 0, -.953, .4, .4, "circle"]])
    return cad.footprint(dict(id="microphone", evidence="test", footprint=data))


def test_vm2020_round_stencil_reduction():
    port = dict(ground=8, x=-.75, y=0, hole=.4572, inner=.96, outer=1.56,
                paste_gap=.1, paste_inner=1.06, paste_axes="orthogonal")
    data = dict(body=[0, 0, 3.76, 2.95], margin=.3, view="top", acoustic_port=port,
                pads=[[1, 1.35, -.965, .65, .65, "circle"]],
                smd_paste_sizes=[[.65, .65, .60, .60]])
    spec = dict(id="vm2020", evidence="p. 6", footprint=data)
    pads = sx.children(cad.footprint(spec), "pad")
    copper, = [p for p in pads if p[1] == "1"]
    paste, = [p for p in pads if "F.Paste" in sx.child(p, "layers")]
    assert copper[3] == paste[3] == "circle"
    assert sx.child(copper, "at") == sx.child(paste, "at")
    assert list(map(float, sx.child(paste, "size")[1:])) == [.60, .60]
    for bad in ([.65, .65, .60, .59], [.65, .65, .60, .60, .01]):
        data["smd_paste_sizes"] = [bad]
        with pytest.raises(ValueError, match="concentric"):
            cad.footprint(spec)


def test_ics40180_stencil_reductions():
    port = dict(ground=3, x=.71, y=0, hole=.9, inner=1.025, outer=1.625,
                paste_gap=.1, paste_inner=1.125, paste_axes="orthogonal")
    data = dict(body=[0, 0, 3.5, 2.65], margin=.3, view="top", acoustic_port=port,
                pads=[[1, -1.364, .8375, .522, .725]],
                smd_paste_sizes=[[.522, .725, .422, .625]])
    fp = cad.footprint(dict(id="ics40180", evidence="Fig. 12", footprint=data))
    paste, = [p for p in sx.children(fp, "pad") if "F.Paste" in sx.child(p, "layers")]
    assert list(map(float, sx.child(paste, "size")[1:])) == [.422, .625]
    windows = sx.children(fp, "fp_poly")
    assert len(windows) == 4
    for i, window in enumerate(windows):
        for _, a, b in sx.children(sx.child(window, "pts"), "xy"):
            x, y = float(a) - .71, float(b)
            assert .562499 <= math.hypot(x, y) <= .812501
            assert min(abs(x), abs(y)) >= .049999
            assert (x > 0, y > 0) == (i in (0, 3), i < 2)


def test_admp401_stencil_overprint_keeps_copper_unchanged():
    fp = microphone(outer=1.68, paste_inner=1.30, paste_outer=1.80)
    default = microphone(outer=1.68, paste_inner=1.30)
    assert sx.children(fp, "pad") == sx.children(default, "pad")
    windows = sx.children(fp, "fp_poly")
    assert len(windows) == 4
    for window in windows:
        radii = [math.hypot(float(x), float(y) - .71)
                 for _, x, y in sx.children(sx.child(window, "pts"), "xy")]
        assert (min(radii), max(radii)) == pytest.approx((.65, .90), abs=1e-6)


def test_clear_port_and_four_paste_openings():
    fp = microphone()
    _, _, ring, hole = sx.children(fp, "pad")
    assert list(ring[1:4]) == ["3", "smd", "custom"]
    assert "F.Paste" not in sx.child(ring, "layers")
    assert hole[2] == "np_thru_hole" and float(sx.value(hole, "drill")) == .7
    circle = sx.child(sx.child(ring, "primitives"), "gr_circle")
    assert float(sx.value(circle, "width")) == pytest.approx(.30)
    for a, b, c in zip(sx.child(ring, "at")[1:], sx.child(circle, "center")[1:],
                       sx.child(hole, "at")[1:], strict=True):
        assert float(a) + float(b) == pytest.approx(float(c))
    windows = sx.children(fp, "fp_poly")
    assert len(windows) == 4
    for i, window in enumerate(windows):
        assert sx.value(window, "layer") == "F.Paste"
        pts = sx.children(sx.child(window, "pts"), "xy")
        assert len(pts) == 50
        for _, a, b in pts:
            x, y = float(a), float(b) - .71
            assert .512499 <= math.hypot(x, y) <= .812501
            assert (x, y, -x, -y)[i] > 0
            assert (abs((x, y)[i % 2]) - abs((y, x)[i % 2])) / math.sqrt(2) >= .099999


@pytest.mark.parametrize("changes", [dict(hole=0), dict(hole=1.025), dict(inner=1.8),
                                     dict(paste_gap=.8), dict(paste_gap=0), dict(ground=1),
                                     dict(y=0), dict(x=1), dict(ground=True), dict(extra=4),
                                     dict(paste_outer=2.2), dict(paste_outer=1.10, paste_inner=1.2),
                                     dict(paste_inner=1.), dict(paste_inner=1.625), dict(paste_axes='other')])
def test_bad_ring(changes):
    with pytest.raises(ValueError):
        microphone(**changes)
