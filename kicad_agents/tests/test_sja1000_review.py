from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

KEY = 'electronic_ic_interface_can_controller_soic_28_nxp_semiconductors_sja1000t_n1_118'


def test_sja1000_pins_and_courtyard():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    assert parts[KEY]['kicad_symbol_variant'] == 'nxp_sja1000'
    assert parts[KEY]['kicad_interface_review_verified']
    assert not parts[KEY]['kicad']['allow_project_fallback']
    directory = Path('parts') / KEY / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert len(pins) == 28 and set(pins) == {str(i) for i in range(1, 29)}
    assert pins['5'] == ('~{RD}/E', 'input')
    assert pins['6'] == ('~{WR}/RD_WR', 'input')
    assert pins['16'] == ('~{INT}', 'open_collector')
    assert all(pins[str(i)][1] == 'power_in' for i in (8, 12, 15, 18, 21, 22))
    assert all(pins[str(i)][1] == 'bidirectional' for i in (1, 2, 23, 24, 25, 26, 27, 28))
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    assert {str(p[1]) for p in cad.sx.children(fp, 'pad')} == {str(i) for i in range(1, 29)}
    rect, = [r for r in cad.sx.children(fp, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-5.95, -9.5)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (5.95, 9.5)


def test_sja1000_rejects_changed_master():
    symbol = cad.Masters().symbol('74xx:74HC595')
    pin = next(p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin'))
    cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
    with pytest.raises(ValueError, match='reviewed 595 master pinout'):
        cad.nxp_sja1000_symbol(symbol)
    master = cad.sx.parse(cad.Masters().footprint_path('Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm').read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('3')
    with pytest.raises(ValueError, match='reviewed SOIC-28W pad geometry'):
        cad.nxp_sot136_courtyard(master)
