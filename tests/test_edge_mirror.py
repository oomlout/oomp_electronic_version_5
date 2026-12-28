"""SparkFun RP-SMA edge jack has a top signal and front/back shell pairs."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def jack():
    return cad.recipe("electronic_connector_rp_sma_edge_mount_sparkfun_wrl_00592")


def test_shell_pairs():
    doc = cad.footprint(jack())
    pads = sx.children(doc, 'pad')
    assert len(pads) == 5
    expected = [('1', 0, 'F')] + [('2', x, s) for x in (-2.54, 2.54) for s in 'FB']
    for p, (n, x, face) in zip(pads, expected):
        assert str(p[1]) == n
        assert list(map(float, sx.child(p, 'at')[1:])) == [x, 2.]
        assert set(sx.child(p, 'layers')[1:]) == {face+'.Cu', face+'.Mask'}
    assert {'F.CrtYd', 'B.CrtYd'} <= {sx.value(r, 'layer') for r in sx.children(doc, 'fp_rect')}


@pytest.mark.parametrize("options", [
    {"smd_no_paste": [1]}, {"edge_mirror_pin": 1}, {"view": "bottom"},
    {"common": {2: 2}}, {"edge_mirror_pin": 3},
])
def test_invalid_mirroring(options):
    spec = jack()
    spec["footprint"].update(options)
    with pytest.raises(ValueError):
        cad.footprint(spec)
