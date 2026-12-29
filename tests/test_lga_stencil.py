"""SARA mask openings extend 0.075 mm beyond the outer toe."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def module():
    return cad.recipe("electronic_module_cellular_lte_cat_m1_nb1_u_blox_sara_r410m_02b")


def test_lara_stencil():
    spec = cad.recipe("electronic_module_cellular_lte_cat_1_u_blox_lara_r6001d_01b")
    pads = sx.children(cad.footprint(spec), "pad")
    assert len(pads) == 200
    assert {int(p[1]) for p in pads if p[1]} == set(range(1, 101))
    paste = {tuple(map(float, sx.child(p, "at")[1:] + sx.child(p, "size")[1:]))
             for p in pads if not p[1]}
    assert len(paste) == 100
    for side in (-1, 1):
        for y in (-1.05, 1.05):
            assert (side * 6.675, y, 1., 1.05) in paste
            assert (side * 8.45, y, 1.05, 1.05) in paste


def test_sara_stencil():
    pads = sx.children(cad.footprint(module()), "pad")
    assert len(pads) == 192
    assert {int(p[1]) for p in pads if p[1]} == set(range(1, 97))
    for pad in pads:
        layers = sx.children(pad, "layers")[0][1:]
        assert layers == (["F.Cu", "F.Mask"] if pad[1] else ["F.Paste"])
    paste = {tuple(map(float, sx.children(p, "at")[0][1:] + sx.children(p, "size")[0][1:]))
             for p in pads if not p[1]}
    expected = {(round(1.1*i, 2), y, .75, 1.55)
                for y in (-7, 7) for i in range(-10, 11)}
    expected.update((x, round(1.1*i, 2), 1.55, .75)
                    for x in (-12, 12) for i in range(-5, 6))
    expected.update((s*x, y, 1.05, 1.05) for s in (-1, 1)
                    for x in (3.05, 6.65, 8.45, 10.25)
                    for y in (-5.25, -3.15, -1.05, 1.05, 3.15, 5.25)
                    if x >= 8 or abs(y) == 5.25)
    assert paste == expected


@pytest.mark.parametrize("override", [
    {"lga_stencil": stencil} for stencil in
    (None, [], [.03], [-.01, .08], [.025, .025], [.025, .39], [.025, .45])
] + [{"smd_no_paste": [1]}, {"paste_offset_y": .02}, {"body": [1, 0, 26, 16]}] + [
    {"lga_inner_trim": trim} for trim in
    ({}, {1: .05}, {97: .05}, {65: -.05}, {65: 1.1}, {"65": .05})
])
def test_reject_bad_lga(override):
    spec = module()
    spec["footprint"].update(override)
    with pytest.raises(ValueError):
        cad.footprint(spec)
