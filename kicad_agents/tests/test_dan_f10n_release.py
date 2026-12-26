"""DAN-F10N-01B-00 integration manual R03 tables 1, 38 and 39."""
from itertools import product
import json

import pytest

from kicad_agents import cad_custom, cad_review, kicad_sexpr as sx
from working_oomp_populate_kicad_reviewed import verify_ordered_masters

KEY = 'electronic_sensor_gnss_module_u_blox_dan_f10n'
DIRECTORY = cad_review.ROOT / 'parts' / KEY / 'data' / 'kicad'


def exported(kind):
    manifest = json.loads((DIRECTORY / 'manifest.json').read_bytes())
    assert manifest['status'] == 'complete'
    asset, = [x for x in manifest['assets'] if x['kind'] == kind]
    return sx.parse((DIRECTORY / asset['file']).read_text('utf8'))


def test_gnss_signal_assignment_and_order_guard():
    part = cad_review.load_yaml(cad_review.ROOT / 'parts_source' / KEY / 'working.yaml')
    verify_ordered_masters(KEY, part, part['kicad'])
    assert 'DAN-F10N-01B-00' in part['kicad_assembly_note']
    for field in ('manufacturer', 'part_number_manufacturer', 'part_number_lcsc', 'part_number_jlcpcb'):
        with pytest.raises(ValueError):
            verify_ordered_masters(KEY, dict(part, **{field: 'unverified'}), part['kicad'])
    symbol, = sx.children(exported('symbol'), 'symbol')
    pins = [p for unit in sx.children(symbol, 'symbol') for p in sx.children(unit, 'pin')]
    actual = {sx.value(p, 'number'): (sx.value(p, 'name'), p[1]) for p in pins}
    assert len(pins) == len(actual) == 57
    assert actual.pop('EP') == ('GND', 'power_in')
    for i in range(1, 57):
        name, kind = actual[str(i)]
        assert name == part['pins'][f'pin_{i}']['name']
        if i in (11, 12, 24, 25, 36, 45, 46):
            assert (name, kind) == ('RESERVED', 'no_connect')
        elif i in (9, 16, 17, 18, 32, 34):
            assert kind == 'input'
        elif i in (10, 20, 39):
            assert kind == 'output'
        elif i == 31:
            assert (name, kind) == ('VCC_RF', 'power_out')
        else:
            assert kind == 'power_in'
            assert name == ('VCC' if i in (52, 53) else 'V_BCKP' if i == 55 else 'GND')


def test_copper_orientation_and_apertures():
    board = exported('machine_solder')
    copper, paste = {}, {}
    for pad in sx.children(board, 'pad'):
        pos = tuple(map(float, sx.child(pad, 'at')[1:3]))
        size = tuple(map(float, sx.child(pad, 'size')[1:3]))
        layers = set(sx.child(pad, 'layers')[1:])
        if pad[1]:
            assert layers == {'F.Cu', 'F.Mask'} and pos not in copper
            copper[pos] = (pad[1], size)
        else:
            assert layers == {'F.Paste'} and pos not in paste
            paste[pos] = size
    assert len(copper) == len(paste) == 100 and copper.keys() == paste.keys()
    # Figure 21 has the pin-one indicator at lower left, on the bottom row.
    for i in range(14):
        u = round(-7.15 + i * 1.1, 2)
        assert copper[u, 8.95] == (str(i + 1), (.8, 1.5))
        assert copper[8.95, -u] == (str(i + 15), (1.5, .8))
        assert copper[-u, -8.95] == (str(i + 29), (.8, 1.5))
        assert copper[-8.95, u] == (str(i + 43), (1.5, .8))
        assert paste[u, 8.95] == paste[-u, -8.95] == (.7, 1.45)
        assert paste[8.95, -u] == paste[-8.95, u] == (1.45, .7)
    for sxn, syn in product((-1, 1), repeat=2):
        for x, y in [(6.65, .95), (6.65, 2.85), (6.65, 4.75), (4.75, .95), (4.75, 2.85),
                     (4.75, 4.75), (4.75, 6.65), (2.85, 4.75), (2.85, 6.65), (.95, 4.75), (.95, 6.65)]:
            assert copper[x*sxn, y*syn] == ('EP', (1.1, 1.1))
            assert paste[x*sxn, y*syn] == (1, 1)
    court, = [r for r in sx.children(board, 'fp_rect') if sx.value(r, 'layer') == 'F.CrtYd']
    assert list(map(float, sx.child(court, 'start')[1:])) == [-10.5, -10.5]
    assert list(map(float, sx.child(court, 'end')[1:])) == [10.5, 10.5]


@pytest.mark.parametrize('sizes', [[], [[1, 1, 1, 1]], [[.8, 1.5, .9, 1.4]], [[.8, 1.5, .7, 1.4]] * 2])
def test_invalid_paste_sizes_rejected(sizes):
    spec = cad_custom.recipe(KEY)
    spec['footprint']['smd_paste_sizes'] = sizes
    with pytest.raises(ValueError, match='paste'):
        cad_custom.footprint(spec)
