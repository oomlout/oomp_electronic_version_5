import json
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad

KEY = 'electronic_ic_driver_cfl_controller_soic_14_infineon_ir2156strpbf'
EXPECTED = {
    '1': ('NC', 'no_connect'), '2': ('VCC', 'power_in'), '3': ('VDC', 'input'),
    '4': ('RT', 'passive'), '5': ('RPH', 'passive'), '6': ('CT', 'passive'),
    '7': ('CPH', 'passive'), '8': ('COM', 'power_in'), '9': ('SD', 'input'),
    '10': ('CS', 'input'), '11': ('LO', 'output'), '12': ('VS', 'passive'),
    '13': ('HO', 'output'), '14': ('VB', 'power_in'),
}

def test_ir2156_partial_pins_and_retained_footprints():
    directory = cad.ROOT / 'parts' / KEY
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    assets = {a['kind']: a for a in manifest['assets']}
    assert set(assets) == {'symbol', 'machine_solder', 'hand_solder'}
    assert assets['symbol']['source'] == '74xx:74HC595'
    assert all(assets[k]['source'] == 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm' for k in ('machine_solder', 'hand_solder'))
    library = cad.sx.parse((directory / 'data/kicad' / assets['symbol']['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    pins = [p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')]
    assert len(pins) == 14
    assert {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1])) for p in pins} == EXPECTED

def test_ir2156_rejects_changed_master():
    symbol = cad.Masters().symbol('74xx:74HC595')
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin') if str(cad.sx.value(p, 'number')) == '1')
    cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
    with pytest.raises(ValueError, match='reviewed 595 master'):
        cad.infineon_ir2156_symbol(symbol)
