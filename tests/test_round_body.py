"""Fabrication outline and polarity of the CVS-1508 mini speaker."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def speaker():
    return cad.recipe("electronic_speaker_through_hole_15_mm_8_ohm_same_sky_cvs_1508")


def test_speaker():
    fp = cad.footprint(speaker())
    circles = {sx.value(c, "layer"): c for c in sx.children(fp, "fp_circle")}
    assert list(map(float, sx.child(circles["F.Fab"], "end")[1:])) == [7.5, 0.]
    assert float(sx.child(circles["F.SilkS"], "center")[2]) < -7.5
    assert [sx.value(r, "layer") for r in sx.children(fp, "fp_rect")] == ["F.CrtYd"]
    pads = sx.children(fp, "pad")
    assert {p[1]: (p[3], float(sx.child(p, "at")[2])) for p in pads} == {
        "1": ("rect", -3.8), "2": ("circle", 3.8)}
    assert all(float(sx.value(p, "drill")) == 1 for p in pads)


@pytest.mark.parametrize("override", [{"body": [0, 0, 14, 15]}, {"round_body": "true"}])
def test_round_body_validation(override):
    spec = speaker()
    spec["footprint"].update(override)
    with pytest.raises(ValueError):
        cad.footprint(spec)
