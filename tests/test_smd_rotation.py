"""Rotated rectangular SMD lands, including the TE 1513634-1 GPS antenna."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def rotated(**changes):
    data = dict(body=[0, 0, 2, 2], margin=.3, view="top",
                pads=[[1, -3, 0, 2, 1], [2, 0, 0, 1, 1]],
                smd_rotation_degrees={"1": 90})
    data.update(changes)
    return cad.footprint(dict(id="rotation_test", evidence="test", footprint=data))


@pytest.mark.parametrize("view, centre, angle", [("top", -3, 90), ("bottom", 3, -90)])
def test_rotation_and_reflection(view, centre, angle):
    fp = rotated(view=view)
    first, second = sx.children(fp, "pad")
    assert list(map(float, sx.child(first, "at")[1:])) == [centre, 0, angle]
    assert list(map(float, sx.child(first, "size")[1:])) == [2, 1]
    assert len(sx.child(second, "at")) == 3
    courtyard, = [c for c in sx.children(fp, "fp_rect") if sx.value(c, "layer") == "F.CrtYd"]
    edge = "start" if centre < 0 else "end"
    assert abs(float(sx.child(courtyard, edge)[1])) == pytest.approx(3.8)


@pytest.mark.parametrize("angles", [None, {}, {"2": False}, {"1": 0}, {"1": 181},
                                     {"1": float("nan")}, {"9": 45}, {"1": 60, 1: 60}])
def test_invalid_rotation(angles):
    with pytest.raises(ValueError):
        rotated(smd_rotation_degrees=angles)


def test_rotated_pad_envelope():
    with pytest.raises(ValueError, match="overlapping"):
        rotated(pads=[[1, 0, 0, 3, .4], [2, 0, 1, .5, .5]])
    with pytest.raises(ValueError):
        rotated(pads=[[1, 0, 0, 3, 2, 1, 1]])
    with pytest.raises(ValueError):
        rotated(smd_paste_sizes=[[2, 1, 1.5, .5]])
    with pytest.raises(ValueError):
        rotated(pads=[[1, -3, 0, 2, 1], [1, 3, 0, 2, 1]])
