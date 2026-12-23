from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters


KEY = 'electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_24_texas_instruments_sn74lvcc4245apwr'


def test_reviewed_generated_switch_and_ti_lands():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    part = parts[KEY]
    assert part['kicad_remaining_logic_verified'] and part['kicad_no_auto_hand_solder']
    assert part['kicad_symbol_variant'] == 'ti_sn74lvcc4245a_dual_supply'
    assert part['kicad_land_pattern'] == 'ti_pw24_example_lands'
    assert not part['kicad']['allow_project_fallback'] and not part['kicad']['hand_solder']
    directory = Path('parts') / KEY / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1]))
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    expected = {'1': ('VCCA', 'power_in'), '2': ('DIR', 'input'),
                '11': ('GND', 'power_in'), '12': ('GND', 'power_in'),
                '13': ('GND', 'power_in'), '22': ('OE', 'input'),
                '23': ('NC', 'no_connect'), '24': ('VCCB', 'power_in')}
    expected.update({str(n + 2): (f'A{n}', 'bidirectional') for n in range(1, 9)})
    expected.update({str(22 - n): (f'B{n}', 'bidirectional') for n in range(1, 9)})
    assert pins == expected
    enable, = [p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')
               if cad.sx.value(p, 'number') == '22']
    assert str(enable[2]) == 'inverted'
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    expected_at = {str(n): (-2.9, round(-3.575 + (n - 1) * .65, 3)) for n in range(1, 13)}
    expected_at.update({str(n): (2.9, round(3.575 - (n - 13) * .65, 3)) for n in range(13, 25)})
    assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == expected_at
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.5, .45) for p in pads)
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-3.9, -4.35)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (3.9, 4.35)
    assert not list((directory / 'hand_solder').glob('*.kicad_mod'))


def test_land_variant_rejects_changed_master():
    master_path = cad.Masters().footprint_path('Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm')
    master = cad.sx.parse(master_path.read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='reviewed TSSOP-24'):
        cad.ti_pw24_example_lands(master)
