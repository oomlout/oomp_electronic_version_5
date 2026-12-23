import json
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad

KEY = 'electronic_ic_driver_peripheral_driver_soic_8_texas_instruments_sn75451bdr'
DIP_KEY = 'electronic_ic_driver_dual_peripheral_and_gate_driver_dip_8_texas_instruments_sn75451bp'

def unit_pins(unit):
    return [(str(cad.sx.value(p, 'number')), str(p[1])) for p in cad.sx.children(unit, 'pin')]

def test_completed_dual_and_open_collector_and_courtyard():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete'
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    assets = {a['kind']: a for a in manifest['assets']}
    assert set(assets) == {'symbol', 'machine_solder'}
    assert assets['symbol']['source'] == '74xx:74LS09'
    library = cad.sx.parse((directory / 'data/kicad' / assets['symbol']['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    units = {str(u[1]).rsplit('_', 2)[-2] + '_' + str(u[1]).rsplit('_', 2)[-1]: u for u in cad.sx.children(symbol, 'symbol')}
    assert set(units) == {'1_1', '2_1', '3_0', '3_1'}
    assert unit_pins(units['1_1']) == [('1', 'input'), ('2', 'input'), ('3', 'open_collector')]
    assert unit_pins(units['2_1']) == [('7', 'input'), ('6', 'input'), ('5', 'open_collector')]
    assert unit_pins(units['3_0']) == [('4', 'power_in'), ('8', 'power_in')]
    for name in ('1_1', '2_1'):
        assert len(cad.sx.children(units[name], 'arc')) == 1
        assert all(str(p[2]) == 'line' for p in cad.sx.children(units[name], 'pin'))
    fp = cad.sx.parse((directory / 'data/kicad' / assets['machine_solder']['file']).read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]) for p in pads} == set(map(str, range(1, 9)))
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.95, .6) for p in pads)
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-3.7, -2.9)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (3.7, 2.9)

def test_master_guard_rejects_a_non_open_collector_gate():
    symbol = cad.Masters().symbol('74xx:74LS09')
    unit = next(u for u in cad.sx.children(symbol, 'symbol') if str(u[1]).endswith('_1_1'))
    pin = next(p for p in cad.sx.children(unit, 'pin') if cad.sx.value(p, 'number') == '3')
    pin[1] = cad.sx.Atom('output')
    with pytest.raises(ValueError, match='reviewed 74LS09 pins'):
        cad.ti_sn75451b_symbol(symbol)

def test_dip_has_verified_symbol_and_stock_footprint_without_fallback():
    directory = cad.ROOT / 'parts' / DIP_KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete'
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    asset, = [a for a in manifest['assets'] if a['kind'] == 'symbol']
    assert all(part['kicad'][k] == 'Package_DIP:DIP-8_W7.62mm' for k in cad.KINDS[1:])
    assert (asset['kind'], asset['source']) == ('symbol', '74xx:74LS09')
    library = cad.sx.parse((directory / 'data/kicad' / asset['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    units = {str(u[1]).rsplit('_', 2)[-2] + '_' + str(u[1]).rsplit('_', 2)[-1]: u for u in cad.sx.children(symbol, 'symbol')}
    assert unit_pins(units['1_1']) == [('1', 'input'), ('2', 'input'), ('3', 'open_collector')]
    assert unit_pins(units['2_1']) == [('7', 'input'), ('6', 'input'), ('5', 'open_collector')]
    assert unit_pins(units['3_0']) == [('4', 'power_in'), ('8', 'power_in')]
