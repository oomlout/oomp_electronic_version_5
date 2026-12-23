from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters


KEY = 'electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_onsemi_fod817as'
MASTER = 'Package_DIP:SMDIP-4_W9.53mm_Clearance8mm'


def test_reviewed_surface_mount_opto():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    part = parts[KEY]
    assert part['kicad_land_pattern'] == 'fairchild_fod817_smd'
    assert part['kicad_no_auto_hand_solder'] and not part['kicad']['allow_project_fallback']
    directory = Path('parts') / KEY / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {cad.sx.value(p, 'number'): str(p[1])
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {str(n): 'passive' for n in range(1, 5)}
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == {
        '1': (-4.5, -1.27), '2': (-4.5, 1.27), '3': (4.5, 1.27), '4': (4.5, -1.27)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.3, 1.5) for p in pads)
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-5.5, -2.8)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (5.5, 2.8)


def test_changed_footprint_master_is_rejected():
    path = cad.Masters().footprint_path(MASTER)
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='reviewed SMDIP-4'):
        cad.fairchild_fod817_smd_lands(master)
