from pathlib import Path

import pytest

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters


PREFIX = 'electronic_ic_optocoupler_phototransistor_output_optocoupler_soic_8_broadcom_limited_hcpl_'


@pytest.mark.parametrize('device', ['0501', '0600'])
def test_reviewed_symbol_and_isolation_lands(device):
    key = PREFIX + device + '_500e'
    parts = {key: {}}
    apply_reviewed_masters(parts)
    part = parts[key]
    assert part['kicad_symbol_variant'] == part['kicad_land_pattern'] == 'broadcom_hcpl_so8'
    assert not part['kicad']['allow_project_fallback']
    directory = Path('parts') / key / 'data/kicad'
    symbol, = cad.sx.children(cad.sx.parse((directory / (key + '.kicad_sym')).read_text(encoding='utf8')), 'symbol')
    pins = {cad.sx.value(pin, 'number'): (cad.sx.value(pin, 'name'), str(pin[1]))
            for unit in cad.sx.children(symbol, 'symbol') for pin in cad.sx.children(unit, 'pin')}
    assert set(pins) == {str(n) for n in range(1, 9)}
    assert pins['1'] == pins['4'] == ('NC', 'no_connect')
    assert pins['6'][1] == 'open_collector'
    assert pins['7'] == (('', 'passive') if device == '0501' else ('EN', 'input'))
    for variant in ('machine_solder', 'hand_solder'):
        footprint, = (directory / variant).glob('*.kicad_mod')
        fp = cad.sx.parse(footprint.read_text(encoding='utf8'))
        pads = cad.sx.children(fp, 'pad')
        expected = {str(n): (-2.795, round(-1.905 + (n - 1) * 1.27, 3)) for n in range(1, 5)}
        expected.update({str(n): (2.795, round(1.905 - (n - 5) * 1.27, 3)) for n in range(5, 9)})
        assert {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pads} == expected
        assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.9, .64) for p in pads)
        assert 2 * (2.795 - 1.9 / 2) == pytest.approx(3.69)
        rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
        assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-4, -3)
        assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (4, 3)


def test_land_variant_rejects_a_changed_master():
    path = cad.Masters().footprint_path('Package_SO:SOIC-8_3.9x4.9mm_P1.27mm')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='reviewed SOIC-8'):
        cad.broadcom_hcpl_so8_lands(master)
