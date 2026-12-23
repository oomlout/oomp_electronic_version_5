from pathlib import Path

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

KEY = 'electronic_ic_interface_rs_232_transceiver_ssop_20_208mil_maxlinear_sp3223eea_l_tr'


def test_sp3223_generated_pins_and_recommended_lands():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    assert parts[KEY]['kicad_symbol_variant'] == 'exar_sp3223'
    assert parts[KEY]['kicad_rs232_review_verified']
    directory = Path('parts') / KEY / 'data/kicad'
    root = cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8'))
    symbol, = cad.sx.children(root, 'symbol')
    pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip(map(str, range(1, 21)), [
        ('~{EN}', 'input'), ('C1+', 'passive'), ('V+', 'power_out'), ('C1-', 'passive'),
        ('C2+', 'passive'), ('C2-', 'passive'), ('V-', 'power_out'), ('T2OUT', 'tri_state'),
        ('R2IN', 'input'), ('R2OUT', 'tri_state'), ('~{STATUS}', 'output'), ('T2IN', 'input'),
        ('T1IN', 'input'), ('~{ONLINE}', 'input'), ('R1OUT', 'tri_state'), ('R1IN', 'input'),
        ('T1OUT', 'tri_state'), ('GND', 'power_in'), ('VCC', 'power_in'), ('~{SHUTDOWN}', 'input')]))
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]) for p in pads} == {str(i) for i in range(1, 21)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (2.25, .43) for p in pads)
    assert {abs(float(cad.sx.child(p, 'at')[1])) for p in pads} == {3.275}
    rect, = [r for r in cad.sx.children(fp, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-4.65, -4)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (4.65, 4)


def test_sp3223_rejects_changed_masters():
    symbol = cad.Masters().symbol('74xx:74HC595')
    pin = next(p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin'))
    cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
    with pytest.raises(ValueError, match='reviewed 595 master pinout'):
        cad.exar_sp3223_symbol(symbol)
    master = cad.sx.parse(cad.Masters().footprint_path('Package_SO:SSOP-20_5.3x7.2mm_P0.65mm').read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('3')
    with pytest.raises(ValueError, match='reviewed SSOP20 master pads'):
        cad.exar_ssop20_recommended_lands(master)


def test_sp3223_fresh_rebuild(tmp_path):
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
