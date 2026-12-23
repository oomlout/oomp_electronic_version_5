import json
import copy
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad

KEY = 'electronic_diode_schottky_sod_323_guangdong_hottech_1n5819ws'

def test_hottech_symbol_polarity_and_reviewed_assets():
    directory = cad.ROOT / 'parts' / KEY
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete'
    assert part['kicad_land_pattern'] == 'hottech_1n5819ws_sod323'
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    assets = {a['kind']: a for a in manifest['assets']}
    assert set(assets) == {'symbol', 'machine_solder', 'hand_solder'}
    assert assets['symbol']['source'] == 'Diode:1N5819WS'
    library = cad.sx.parse((directory / 'data/kicad' / assets['symbol']['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    pins = [p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')]
    assert {str(cad.sx.value(p, 'number')): str(cad.sx.value(p, 'name')) for p in pins} == {'1': 'K', '2': 'A'}
    assert all(str(p[1]) == 'passive' for p in pins)
    fp = cad.sx.parse((directory / 'data/kicad' / assets['machine_solder']['file']).read_text(encoding='utf8'))
    pads = {str(p[1]): p for p in cad.sx.children(fp, 'pad')}
    assert set(pads) == {'1', '2'}
    assert float(cad.sx.child(pads['1'], 'at')[1]) < float(cad.sx.child(pads['2'], 'at')[1])
    for kind in ('machine_solder', 'hand_solder'):
        fp = cad.sx.parse((directory / 'data/kicad' / assets[kind]['file']).read_text(encoding='utf8'))
        pads = {str(p[1]): p for p in cad.sx.children(fp, 'pad')}
        for n, x in [('1', -1.075), ('2', 1.075)]:
            assert tuple(map(float, cad.sx.child(pads[n], 'at')[1:3])) == (x, 0)
            assert tuple(map(float, cad.sx.child(pads[n], 'size')[1:3])) == (.7, .7)
            assert pads[n][3] == 'rect'
        lines = [x for x in cad.sx.children(fp, 'fp_line') if cad.sx.value(x, 'layer') == 'F.CrtYd']
        corners = {tuple(map(float, cad.sx.child(x, end)[1:3])) for x in lines for end in ('start', 'end')}
        assert len(lines) == 4 and corners == {(-1.7, -.95), (-1.7, .95), (1.7, -.95), (1.7, .95)}
        assert 1.7 - 1.425 >= .25 and .95 - .7 >= .25 - 1e-9


def test_hottech_land_adaptation_rejects_changed_master():
    path = cad.Masters().footprint_path('Diode_SMD:D_SOD-323')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    changed = copy.deepcopy(master)
    cad.sx.child(cad.sx.children(changed, 'pad')[0], 'size')[1] = cad.sx.Atom('0.8')
    with pytest.raises(ValueError, match='reviewed SOD-323 pads'):
        cad.hottech_1n5819ws_lands(changed)
