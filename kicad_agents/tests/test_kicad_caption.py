from xml.etree import ElementTree

import pytest

from kicad_agents.kicad_render_action import strip_footprint_caption


def plotted(label, rotated):
    text = f'<text x="-3.4" y="0.5"\nopacity="0">{label}</text>'
    if rotated:
        text = f'<g transform="rotate(-90.000000 -3.400000 0.000000)">\n{text}\n</g>'
    return text + f'\n<g class="stroked-text"><desc>{label}</desc>\n<path d="M1 2 L3 4" /></g>'


@pytest.mark.parametrize('rotated', [True, False])
def test_strip_only_value_caption(rotated):
    ref, mark = plotted('REF**', True), plotted('3IN4Z', False)
    caption = plotted('part.12', rotated)
    svg = f'<svg><g>{ref}{caption}{mark}</g></svg>'
    output = strip_footprint_caption(svg, 'part.12')
    ElementTree.fromstring(output)
    assert output == f'<svg><g>{ref}{mark}</g></svg>'


@pytest.mark.parametrize('count', [0, 2])
def test_reject_missing_or_ambiguous_captions(count):
    data = plotted('partX12', True) + count * plotted('part.12', True)
    with pytest.raises(RuntimeError, match=f'found {count}'):
        strip_footprint_caption(data, 'part.12')
