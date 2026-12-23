from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

KEY = 'electronic_ic_clock_management_zero_delay_clock_buffer_soic_16_infineon_cypress_semicon_cy2308sxi_1'


def test_cy2308_generated_pins_and_courtyard():
    extras = {KEY: {}}
    apply_reviewed_masters(extras)
    assert extras[KEY]['kicad_symbol_variant'] == 'cypress_cy2308'
    assert extras[KEY]['kicad_clock_pld_review_verified']
    assert not extras[KEY]['kicad']['allow_project_fallback']
    directory = Path('parts') / KEY / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': ('REF', 'input'), '2': ('CLKA1', 'tri_state'), '3': ('CLKA2', 'tri_state'),
                    '4': ('VDD', 'power_in'), '5': ('GND', 'power_in'), '6': ('CLKB1', 'tri_state'),
                    '7': ('CLKB2', 'tri_state'), '8': ('S2', 'input'), '9': ('S1', 'input'),
                    '10': ('CLKB3', 'tri_state'), '11': ('CLKB4', 'tri_state'), '12': ('GND', 'power_in'),
                    '13': ('VDD', 'power_in'), '14': ('CLKA3', 'tri_state'), '15': ('CLKA4', 'tri_state'),
                    '16': ('FBK', 'input')}
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    assert {str(p[1]) for p in cad.sx.children(fp, 'pad')} == {str(i) for i in range(1, 17)}
    rect, = [r for r in cad.sx.children(fp, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-3.7, -5.4)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (3.7, 5.4)


def test_cy2308_rejects_changed_master():
    symbol = cad.Masters().symbol('74xx:74HC595')
    pin = next(p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin'))
    cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
    with pytest.raises(ValueError, match='reviewed 595 master pinout'):
        cad.cypress_cy2308_symbol(symbol)
