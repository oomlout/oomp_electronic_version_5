from pathlib import Path
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad

KEY = 'electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_nexperia_74alvc164245dgg_11'
NAMES = ['1DIR','1B0','1B1','GND','1B2','1B3','VCC(B)','1B4','1B5','GND','1B6','1B7','2B0','2B1','GND','2B2','2B3','VCC(B)','2B4','2B5','GND','2B6','2B7','2DIR','~{2OE}','2A7','2A6','GND','2A5','2A4','VCC(A)','2A3','2A2','GND','2A1','2A0','1A7','1A6','GND','1A5','1A4','VCC(A)','1A3','1A2','GND','1A1','1A0','~{1OE}']

def test_separate_supplies_and_fresh_rebuild(tmp_path):
    from working_oomp_populate_kicad import add_kicad_details
    directory = Path('parts') / KEY
    root = cad.sx.parse((directory / 'data/kicad' / (KEY + '.kicad_sym')).read_text(encoding='utf8'))
    symbol, = cad.sx.children(root, 'symbol')
    pins = {str(cad.sx.value(p, 'number')): p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    assert [str(cad.sx.value(pins[str(i)], 'name')) for i in range(1,49)] == NAMES
    for p in pins.values():
        name = str(cad.sx.value(p, 'name'))
        if len(name) == 3 and name[0] in '12' and name[1] in 'AB' and name[2].isdigit(): assert p[1] == 'bidirectional'
    assert pins['7'][1] == pins['31'][1] == 'power_in'
    assert cad.sx.child(pins['7'], 'hide') is None and cad.sx.child(pins['31'], 'hide') is None
    assert cad.sx.child(pins['18'], 'hide') is not None and cad.sx.child(pins['42'], 'hide') is not None
    position = lambda n: tuple(map(float, cad.sx.child(pins[n], 'at')[1:3]))
    assert position('7') == position('18') and position('31') == position('42') and position('7') != position('31')
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    add_kicad_details(part)
    new = tmp_path / KEY; new.mkdir(); (new / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf8')
    masters = cad.Masters(); history = {KEY: {'symbols':['Device:R'], 'footprints':['MountingHole:MountingHole_3mm']}}
    manifest = cad.build_part(new, masters, history)
    assert manifest['status'] == 'complete' and cad.library_current(part, new, masters, history)
    assert {a['kind'] for a in manifest['assets']} == {'symbol','machine_solder'}
    symbol_asset, = [a for a in manifest['assets'] if a['kind'] == 'symbol']
    assert 'dual-supply translating transceiver' in symbol_asset['symbol_metadata']['Description']
    assert '30-ohm' not in symbol_asset['symbol_metadata']['Description']
    assert part['kicad']['allow_project_fallback'] is False

def test_changed_master_rejected():
    symbol = cad.Masters().symbol('74xx:MC74LCX16245DT')
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin'))
    cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
    with pytest.raises(ValueError, match='reviewed 48-pin transceiver master'):
        cad.nexperia_164245_symbol(symbol)
