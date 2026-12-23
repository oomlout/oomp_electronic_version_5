from pathlib import Path

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

KEY = 'electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711'


def test_hx711_exact_pinout_and_maximum_body_courtyard():
    parts = {KEY: {}}
    apply_reviewed_masters(parts)
    assert parts[KEY]['kicad_hx711_review_verified']
    assert not parts[KEY]['kicad']['allow_project_fallback']
    directory = Path('parts') / KEY / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (KEY + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {str(cad.sx.value(p, 'number')): str(cad.sx.value(p, 'name'))
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip(map(str, range(1, 17)), ['VSUP', 'BASE', 'AVDD', 'VFB', 'AGND', 'VBG',
                    'INA-', 'INA+', 'INB-', 'INB+', 'PD_SCK', 'DOUT', 'XO', 'XI', 'RATE', 'DVDD']))
    footprint, = (directory / 'machine_solder').glob('*.kicad_mod')
    fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
    assert {str(p[1]) for p in cad.sx.children(fp, 'pad')} == {str(i) for i in range(1, 17)}
    rect, = [r for r in cad.sx.children(fp, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-3.7, -5.4)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (3.7, 5.4)
