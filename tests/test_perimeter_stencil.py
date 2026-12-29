"""ZTE MG2639_V3 section 6.1.4 asymmetric perimeter stencil."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def module():
    return cad.recipe("electronic_module_cellular_gsm_gprs_gps_zte_mg2639_v3")


def test_zte_all_four_edges():
    pads = sx.children(cad.footprint(module()), "pad")
    assert len(pads) == 120
    assert {int(p[1]) for p in pads if p[1]} == set(range(1, 61))
    for pad in pads:
        assert sx.child(pad, "layers")[1:] == (["F.Cu", "F.Mask"] if pad[1] else ["F.Paste"])
    paste = {tuple(map(float, sx.child(p, "at")[1:] + sx.child(p, "size")[1:]))
             for p in pads if not p[1]}
    expected = {(8 - 1.5*i, -14.8, .9, 2.8) for i in range(14)}
    expected.update((-12.5, -9.5 + 1.5*i, 2.8, .9) for i in range(14))
    expected.update((-11.5 + 1.5*i, 14.8, .9, 2.8) for i in range(16))
    expected.update((12.5, round(10.55 - 1.5*i, 2), 2.8, .9) for i in range(16))
    assert paste == expected


@pytest.mark.parametrize("override", [
    {"perimeter_stencil": stencil} for stencil in
    (None, [], [.3, .1], [.3, -.1, .5], [2, .1, .5], [.3, .55, .5], [.3, .1, 1.3])
] + [{"body": [0, 0, 20, 20]}, {"smd_no_paste": [1]}, {"lga_stencil": [.1, .2]}])
def test_reject_invalid_perimeter(override):
    spec = module()
    spec["footprint"].update(override)
    with pytest.raises(ValueError):
        cad.footprint(spec)
