from pathlib import Path
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad

KEY = 'electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_onsemi_74lcx16374mtdx'
NAMES = ['~{OE1}', 'O0', 'O1', 'GND', 'O2', 'O3', 'VCC', 'O4', 'O5', 'GND', 'O6', 'O7', 'O8', 'O9', 'GND', 'O10', 'O11', 'VCC', 'O12', 'O13', 'GND', 'O14', 'O15', '~{OE2}', 'CP2', 'I15', 'I14', 'GND', 'I13', 'I12', 'VCC', 'I11', 'I10', 'GND', 'I9', 'I8', 'I7', 'I6', 'GND', 'I5', 'I4', 'VCC', 'I3', 'I2', 'GND', 'I1', 'I0', 'CP1']

def test_generated_and_fresh_rebuild(tmp_path):
    from working_oomp_populate_kicad import add_kicad_details
    directory = Path('parts') / KEY
    root = cad.sx.parse((directory / 'data/kicad' / (KEY + '.kicad_sym')).read_text(encoding='utf8'))
    sym, = cad.sx.children(root, 'symbol')
    pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]), str(p[2])) for u in cad.sx.children(sym, 'symbol') for p in cad.sx.children(u, 'pin')}
    assert [pins[str(i)][0] for i in range(1, 49)] == NAMES
    for name, typ, shape in pins.values():
        if name.startswith('I') and name[1:].isdigit(): assert typ == 'input'
        if name.startswith('O') and name[1:].isdigit(): assert typ == 'tri_state'
        if name.startswith('CP'): assert typ == 'input' and shape == 'clock'
    fp = cad.sx.parse((directory / 'data/kicad/machine_solder' / (KEY + '.kicad_mod')).read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]) for p in pads} == {str(i) for i in range(1, 49)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.0, .32) for p in pads)
    assert {abs(float(cad.sx.child(p, 'at')[1])) for p in pads} == {3.725}
    rect, = [r for r in cad.sx.children(fp, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-4.5, -6.8)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (4.5, 6.8)
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    add_kicad_details(part)
    new = tmp_path / KEY
    new.mkdir()
    (new / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf8')
    masters = cad.Masters()
    history = {KEY: {'symbols': ['Device:R'], 'footprints': ['MountingHole:MountingHole_3mm']}}
    manifest = cad.build_part(new, masters, history)
    assert manifest['status'] == 'complete' and cad.library_current(part, new, masters, history)
    assert {a['kind'] for a in manifest['assets']} == {'symbol', 'machine_solder'}
    land, = [a for a in manifest['assets'] if a['kind'] == 'machine_solder']
    assert 'onsemi case 1201-01 recommended' in land['land_pattern_evidence']
    assert part['kicad']['allow_project_fallback'] is False

def test_changed_master_rejected():
    symbol = cad.Masters().symbol('74xx:MC74LCX16245DT')
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin'))
    cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
    with pytest.raises(ValueError, match='reviewed 48-pin transceiver master'):
        cad.onsemi_lcx16374_symbol(symbol)
