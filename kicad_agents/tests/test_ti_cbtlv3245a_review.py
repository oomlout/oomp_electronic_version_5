from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters


KEY = 'electronic_ic_logic_octal_fet_bus_switch_tssop_20_texas_instruments_sn74cbtlv3245apwr'


def test_reviewed_generated_switch_and_ti_lands():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    part = parts[KEY]
    assert part['kicad_ti_bus_switch_verified'] and part['kicad_no_auto_hand_solder']
    assert part['kicad_symbol_variant'] == 'ti_sn74cbtlv3245a_single_enable'
    assert part['kicad_land_pattern'] == 'ti_pw20_example_lands'
    assert not part['kicad']['allow_project_fallback'] and not part['kicad']['hand_solder']
    directory = Path('parts') / KEY / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1]))
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    expected = {'1': ('NC', 'no_connect'), '10': ('GND', 'power_in'),
                '19': ('~{OE}', 'input'), '20': ('VCC', 'power_in')}
    expected.update({str(n + 1): (f'A{n}', 'passive') for n in range(1, 9)})
    expected.update({str(19 - n): (f'B{n}', 'passive') for n in range(1, 9)})
    assert pins == expected
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    expected_at = {str(n): (-2.9, round(-2.925 + (n - 1) * .65, 3)) for n in range(1, 11)}
    expected_at.update({str(n): (2.9, round(2.925 - (n - 11) * .65, 3)) for n in range(11, 21)})
    assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == expected_at
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.5, .45) for p in pads)
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-3.9, -3.7)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (3.9, 3.7)
    assert not list((directory / 'hand_solder').glob('*.kicad_mod'))


def test_land_variant_rejects_changed_master():
    master_path = cad.Masters().footprint_path('Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm')
    master = cad.sx.parse(master_path.read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='reviewed TSSOP-20'):
        cad.ti_pw20_example_lands(master)
