from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

KEY = 'electronic_ic_optocoupler_phototransistor_output_sop_4_175mil_lite_on_ltv_217_b_g'
MASTER = 'Package_SO:SOP-4_4.4x2.6mm_P1.27mm'


def test_reviewed_ltv217():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    part = parts[KEY]
    assert part['kicad_land_pattern'] == 'liteon_ltv217'
    assert part['kicad_no_auto_hand_solder'] and not part['kicad']['allow_project_fallback']
    directory = Path('parts') / KEY / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {str(cad.sx.value(p, 'number')): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': (-7.62, 2.54), '2': (-7.62, -2.54), '3': (7.62, -2.54), '4': (7.62, 2.54)}
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == {'1': (-3.1875, -.635), '2': (-3.1875, .635), '3': (3.1875, .635), '4': (3.1875, -.635)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.625, .8) for p in pads)
    assert .8 >= .5 + .25
    assert 3.1875 - 1.625 / 2 < 6.3 / 2 and 3.1875 + 1.625 / 2 > 7.2 / 2
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-4.25, -1.7)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (4.25, 1.7)


def test_changed_master_rejected():
    master = cad.sx.parse(cad.Masters().footprint_path(MASTER).read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='reviewed SOP-4'):
        cad.liteon_ltv217_lands(master)
