from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

KEY = 'electronic_ic_optocoupler_phototransistor_output_smd_4p_lite_on_ltv_817s_ta1_c'
MASTER = 'Package_DIP:SMDIP-4_W9.53mm_Clearance8mm'


def test_reviewed_ltv817s():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    part = parts[KEY]
    assert part['kicad_land_pattern'] == 'liteon_ltv817s'
    assert part['kicad_no_auto_hand_solder'] and not part['kicad']['allow_project_fallback']
    directory = Path('parts') / KEY / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {str(cad.sx.value(p, 'number')): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': (-7.62, 2.54), '2': (-7.62, -2.54), '3': (7.62, -2.54), '4': (7.62, 2.54)}
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == {'1': (-4.76, -1.27), '2': (-4.76, 1.27), '3': (4.76, 1.27), '4': (4.76, -1.27)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.52, 1.78) for p in pads)
    for toe in (9.86 / 2, 10.46 / 2):
        assert min(4.76 + 1.52 / 2, toe) - max(4.76 - 1.52 / 2, toe - .75) >= .75 - 1e-9
    assert 1.78 >= 1.30 + .25
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-5.8, -2.8)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (5.8, 2.8)


def test_changed_master_rejected():
    master = cad.sx.parse(cad.Masters().footprint_path(MASTER).read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='reviewed SMDIP-4'):
        cad.liteon_ltv817s_lands(master)
