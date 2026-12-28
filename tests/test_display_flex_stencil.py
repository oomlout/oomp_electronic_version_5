"""Flex leads on Adafruit's wrap-under TFT are soldered without a stencil."""
import pytest

from kicad_agents import cad_custom as cad
from kicad_agents import kicad_sexpr as sx


def panel():
    return cad.recipe("electronic_display_tft_1_14_inch_135_x_240_pixel_13_pin_zhongjingyuan_zjy114ips")


def test_wrapunder_flex_no_paste():
    spec = panel()
    pads = sx.children(cad.footprint(spec), 'pad')
    assert len(pads) == 15
    ends = [p for p in pads if p[1]]
    assert {str(p[1]) for p in ends} == {str(i) for i in range(1, 14)}
    assert all(set(sx.child(p, 'layers')[1:]) == {'F.Cu', 'F.Mask'} for p in ends)
    assert all(p[2] == 'np_thru_hole' for p in pads if not p[1])
    spec['footprint']['smd_no_paste'] = [1]
    for p in sx.children(cad.footprint(spec), 'pad'):
        if p[1]:
            assert ('F.Paste' in sx.child(p, 'layers')) == (p[1] != '1')


@pytest.mark.parametrize('dry', [[1, '1'], [15], True])
def test_reject_invalid_exclusion(dry):
    spec = panel()
    spec['footprint']['smd_no_paste'] = dry
    with pytest.raises(ValueError, match='stencil exclusion'):
        cad.footprint(spec)
