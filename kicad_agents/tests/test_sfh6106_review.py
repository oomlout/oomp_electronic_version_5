from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

KEY = 'electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_vishay_intertech_sfh6106_1x001t'
MASTER = 'Package_DIP:SMDIP-4_W9.53mm_Clearance8mm'


def test_reviewed_sfh6106():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    part = parts[KEY]
    assert part['kicad_symbol_variant'] == part['kicad_land_pattern'] == 'vishay_sfh6106'
    assert part['kicad_no_auto_hand_solder'] and not part['kicad']['allow_project_fallback']
    directory = Path('parts') / KEY / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {str(cad.sx.value(p, 'number')): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': (-7.62, 2.54), '2': (-7.62, -2.54), '3': (7.62, 2.54), '4': (7.62, -2.54)}
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == {'1': (-4.76, -1.27), '2': (-4.76, 1.27), '3': (4.76, 1.27), '4': (4.76, -1.27)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.52, 1.78) for p in pads)
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-5.8, -2.7)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (5.8, 2.7)


def test_changed_masters_rejected():
    footprint = cad.sx.parse(cad.Masters().footprint_path(MASTER).read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(footprint, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='reviewed SMDIP-4'):
        cad.vishay_sfh6106_lands(footprint)
    symbol = cad.Masters().symbol('Isolator:PC817')
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin'))
    cad.sx.child(pin, 'at')[1] = cad.sx.Atom('0')
    with pytest.raises(ValueError, match='reviewed PC817 symbol'):
        cad.vishay_sfh6106_symbol(symbol)
