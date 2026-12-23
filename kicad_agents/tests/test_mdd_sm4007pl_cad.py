import copy
import json

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad

KEY = 'electronic_diode_rectifier_sod_123fl_mdd_microdiode_semiconductor_sm4007pl'


def test_exact_mdd_symbol_and_reference_lands():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete' and part['kicad']['allow_project_fallback'] is False
    assert part['kicad_land_pattern'] == 'mdd_sm4007pl_sod123fl'
    assert cad.library_current(part, directory)
    assets = {a['kind']: a for a in manifest['assets']}
    assert set(assets) == {'symbol', 'machine_solder'}
    library = cad.sx.parse((directory / 'data/kicad' / assets['symbol']['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    pins = [p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')]
    assert {str(cad.sx.value(p, 'number')): str(cad.sx.value(p, 'name')) for p in pins} == {'1': 'K', '2': 'A'}
    fp = cad.sx.parse((directory / 'data/kicad' / assets['machine_solder']['file']).read_text(encoding='utf8'))
    pads = {str(p[1]): p for p in cad.sx.children(fp, 'pad')}
    for n, x in [('1', -1.6), ('2', 1.6)]:
        assert tuple(map(float, cad.sx.child(pads[n], 'at')[1:3])) == (x, 0)
        assert tuple(map(float, cad.sx.child(pads[n], 'size')[1:3])) == (1.2, 1.2)
        assert pads[n][3] == 'rect'
    lines = [x for x in cad.sx.children(fp, 'fp_line') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    corners = {tuple(map(float, cad.sx.child(x, end)[1:3])) for x in lines for end in ('start', 'end')}
    assert len(lines) == 4 and corners == {(-2.5, -1.25), (-2.5, 1.25), (2.5, -1.25), (2.5, 1.25)}
    silk = [x for x in cad.sx.children(fp, 'fp_line') if cad.sx.value(x, 'layer') == 'F.SilkS']
    bar = [x for x in silk if all(float(cad.sx.child(x, end)[1]) == -2.4 for end in ('start', 'end'))]
    assert len(bar) == 1 and 2.4 - 2.2 - .06 >= .12 - 1e-9


def test_mdd_adaptation_rejects_changed_master():
    path = cad.Masters().footprint_path('Diode_SMD:D_SOD-123F')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    changed = copy.deepcopy(master)
    cad.sx.child(cad.sx.children(changed, 'pad')[0], 'size')[1] = cad.sx.Atom('1.3')
    with pytest.raises(ValueError, match='reviewed SOD-123F pads'):
        cad.mdd_sm4007pl_lands(changed)
