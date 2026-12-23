import json
from pathlib import Path
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad

KEY = 'electronic_ic_driver_high_side_gate_driver_soic_8_infineon_ir2117strpbf'
EXPECTED = {'1': ('VCC', 'power_in'), '2': ('IN', 'input'), '3': ('COM', 'power_in'),
            '4': ('NC', 'no_connect'), '5': ('NC', 'no_connect'), '6': ('VS', 'passive'),
            '7': ('HO', 'output'), '8': ('VB', 'passive')}

def pins(symbol):
    return {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
            for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}

def test_completed_symbol_and_retained_footprints():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete'
    assert {(a['kind'], a['source']) for a in manifest['assets']} == {
        ('symbol', 'Driver_FET:IR2111'),
        ('machine_solder', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'),
        ('hand_solder', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm')}
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    symbol_asset, = [a for a in manifest['assets'] if a['kind'] == 'symbol']
    lib = cad.sx.parse((directory / 'data/kicad' / symbol_asset['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(lib, 'symbol')
    assert pins(symbol) == EXPECTED
    for asset in manifest['assets']:
        if asset['kind'] != 'symbol':
            fp = cad.sx.parse((directory / 'data/kicad' / asset['file']).read_text(encoding='utf8'))
            pads = cad.sx.children(fp, 'pad')
            assert {str(p[1]) for p in pads} == set(map(str, range(1, 9)))
            assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.78, .72) for p in pads)
            rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
            assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-3.7, -3.0)
            assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (3.7, 3.0)

def test_changed_master_rejected():
    symbol = cad.Masters().symbol('Driver_FET:IR2111')
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin') if cad.sx.value(p, 'number') == '4')
    pin[1] = cad.sx.Atom('input')
    with pytest.raises(ValueError, match='reviewed IR2111'):
        cad.infineon_ir2117_symbol(symbol)
