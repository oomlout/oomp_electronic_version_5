from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

PARTS = {
    'electronic_ic_optocoupler_photodarlington_output_optocoupler_sop_4_toshiba_tlp127_tpl_u_f': ('Isolator:TLP127', 'open_collector'),
    'electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_toshiba_tlp124_bv_tpl_f': ('Isolator:TLP185', 'passive'),
}
MASTER = 'Package_SO:Toshiba_SOIC-4-6_4.4x3.6mm_P1.27mm'


@pytest.mark.parametrize('key', PARTS)
def test_reviewed_toshiba_parts(key):
    parts = {key: {}}
    apply_reviewed_masters(parts)
    part = parts[key]
    assert part['kicad']['symbol'] == PARTS[key][0]
    assert part['kicad_land_pattern'] == 'toshiba_mfsop6_courtyard'
    assert part['kicad_no_auto_hand_solder'] and not part['kicad']['allow_project_fallback']
    directory = Path('parts') / key / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (key + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {str(cad.sx.value(p, 'number')): str(p[1]) for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': 'passive', '3': 'passive', '4': 'passive', '6': PARTS[key][1]}
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    pads = cad.sx.children(fp, 'pad')
    assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == {
        '1': (-3.15, -1.27), '3': (-3.15, 1.27), '4': (3.15, 1.27), '6': (3.15, -1.27)}
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.2, .8) for p in pads)
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-4, -2.15)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (4, 2.15)


def test_changed_master_rejected():
    master = cad.sx.parse(cad.Masters().footprint_path(MASTER).read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='reviewed 11-4C1 master'):
        cad.toshiba_mfsop6_courtyard(master)
