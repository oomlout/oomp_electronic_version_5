from pathlib import Path
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

KEY = 'electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_texas_instruments_sn74lvch16245adggr'
MASTER = 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'

def test_ti_dgg48_generated_geometry_and_pinout():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    assert parts[KEY]['kicad_symbol_variant'] == 'ti_sn74lvch16245a'
    directory = Path('parts') / KEY / 'data/kicad'
    root = cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8'))
    symbol, = cad.sx.children(root, 'symbol')
    pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1])) for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    names = ['1DIR','1B1','1B2','GND','1B3','1B4','VCC','1B5','1B6','GND','1B7','1B8','2B1','2B2','GND','2B3','2B4','VCC','2B5','2B6','GND','2B7','2B8','2DIR','~{2OE}','2A8','2A7','GND','2A6','2A5','VCC','2A4','2A3','GND','2A2','2A1','1A8','1A7','GND','1A6','1A5','VCC','1A4','1A3','GND','1A2','1A1','~{1OE}']
    assert [pins[str(i)][0] for i in range(1, 49)] == names
    assert all(pins[str(i)][1] == 'input' for i in (1, 24, 25, 48))
    assert all(t == 'bidirectional' for n, t in pins.values() if n[0].isdigit() and len(n) == 3 and n[1] in 'AB')
    path, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(path.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]) for p in pads} == {str(i) for i in range(1, 49)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.5, .3) for p in pads)
    assert {abs(float(cad.sx.child(p, 'at')[1])) for p in pads} == {3.75}
    rect, = [r for r in cad.sx.children(fp, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-4.75, -6.7)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (4.75, 6.7)

def test_ti_dgg48_rejects_changed_master():
    masters = cad.Masters()
    symbol = masters.symbol('74xx:MC74LCX16245DT')
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin'))
    cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
    with pytest.raises(ValueError, match='reviewed 48-pin transceiver master'):
        cad.ti_sn74lvch16245a_symbol(symbol)
    fp = cad.sx.parse(masters.footprint_path(MASTER).read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(fp, 'pad')[0], 'size')[1] = cad.sx.Atom('3')
    with pytest.raises(ValueError, match='reviewed TSSOP48 master pads'):
        cad.ti_dgg48_example_lands(fp)

def test_ti_dgg48_fresh_rebuild(tmp_path):
    from working_oomp_populate_kicad import add_kicad_details
    part = yaml.safe_load((cad.ROOT / 'parts' / KEY / 'working.yaml').read_text(encoding='utf8'))
    add_kicad_details(part)
    directory = tmp_path / KEY
    directory.mkdir()
    (directory / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf8')
    masters = cad.Masters()
    history = {KEY: {'symbols': ['Device:R'], 'footprints': ['MountingHole:MountingHole_3mm']}}
    manifest = cad.build_part(directory, masters, history)
    assert manifest['status'] == 'complete'
    assert {asset['kind'] for asset in manifest['assets']} == {'symbol', 'machine_solder'}
    assert cad.library_current(part, directory, masters, history)
