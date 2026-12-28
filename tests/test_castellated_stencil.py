"""Stepped stencil openings on NEO modules are separate from copper."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def module():
    return cad.recipe("electronic_module_gnss_u_blox_neo_m9n_00b")


def test_neo_stencil():
    pads = sx.children(cad.footprint(module()), "pad")
    copper = [p for p in pads if p[1]]
    assert len(copper) == 24
    assert all(sx.children(p, "layers")[0][1:] == ["F.Cu", "F.Mask"] for p in copper)
    paste = [p for p in pads if not p[1]]
    assert len(paste) == 48
    assert all(sx.children(p, "layers")[0][1:] == ["F.Paste"] for p in paste)
    openings = {tuple(map(float, sx.children(p, "at")[0][1:] + sx.children(p, "size")[0][1:]))
                for p in paste}
    assert openings == {(side*x, y, width, height)
                        for side in (-1, 1)
                        for y in (-7, -5.9, -4.8, -3.7, -2.6, -1.5, -.4, 2.6, 3.7, 4.8, 5.9, 7)
                        for x, width, height in ((5.65, .9, .6), (6.70, 1.2, .8))}


@pytest.mark.parametrize("options", [
    {"castellated_stencil": stencil}
    for stencil in (None, [.8], [-.1, .6, 1.0], [1.2, .6, 1.2], [.9, .9, 1.2], [.9, .6, .4])
] + [{"smd_no_paste": [2]}, {"smd_paste_sizes": [[1.8, .8, 1.5, .5]]}])
def test_reject_bad_castellated_stencil(options):
    spec = module()
    spec["footprint"].update(options)
    with pytest.raises(ValueError):
        cad.footprint(spec)
