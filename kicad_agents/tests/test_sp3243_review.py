from pathlib import Path

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad

KEY = 'electronic_ic_interface_rs_232_transceiver_ssop_28_208mil_maxlinear_sp3243eea_l_tr'
EXPECTED = [('C2+','passive'),('C2-','passive'),('V-','power_out'),('R1IN','input'),
            ('R2IN','input'),('R3IN','input'),('R4IN','input'),('R5IN','input'),
            ('T1OUT','tri_state'),('T2OUT','tri_state'),('T3OUT','tri_state'),('T3IN','input'),
            ('T2IN','input'),('T1IN','input'),('R5OUT','tri_state'),('R4OUT','tri_state'),
            ('R3OUT','tri_state'),('R2OUT','tri_state'),('R1OUT','tri_state'),('~{R2OUT}','output'),
            ('~{STATUS}','output'),('~{SHUTDOWN}','input'),('~{ONLINE}','input'),('C1-','passive'),
            ('GND','power_in'),('VCC','power_in'),('V+','power_out'),('C1+','passive')]


def test_sp3243_generated_symbol():
    directory = Path('parts') / KEY / 'data/kicad'
    root = cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8'))
    symbol, = cad.sx.children(root, 'symbol')
    pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip(map(str, range(1, 29)), EXPECTED))


def test_sp3243_rejects_changed_master():
    symbol = cad.Masters().symbol('74xx:74HC595')
    pin = next(p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin'))
    cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
    with pytest.raises(ValueError, match='reviewed 595 master pinout'):
        cad.exar_sp3243_symbol(symbol)


def test_sp3243_fresh_partial_rebuild(tmp_path):
    from working_oomp_populate_kicad import add_kicad_details

    part = yaml.safe_load((cad.ROOT / 'parts' / KEY / 'working.yaml').read_text(encoding='utf8'))
    add_kicad_details(part)
    directory = tmp_path / KEY
    directory.mkdir()
    (directory / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf8')
    masters = cad.Masters()
    history = {KEY: {'symbols': ['Device:R'], 'footprints': ['MountingHole:MountingHole_3mm']}}
    manifest = cad.build_part(directory, masters, history)
    assert manifest['status'] == 'partial_approved'
    assert {asset['kind'] for asset in manifest['assets']} == {'symbol'}
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory, masters, history)
