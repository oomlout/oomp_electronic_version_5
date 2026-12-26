import json

import pytest

from kicad_agents import cad_review, kicad_sexpr as sx
from working_oomp_populate_ic_extra import main as ic_extras
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_reviewed import EPM1270, verify_ordered_masters


def test_epm1270_removes_fallback_body_and_unverified_drawing():
    key = 'electronic_ic_cpld_cpld_1270_macrocells_tqfp_144_intel_altera_epm1270t144c5n'
    part = {'dimensions_mm': {'length': 10, 'width': 5},
            'ic_dimensions_mm': {'unverified': True}, 'package_drawing': {'unverified': True}}
    ic_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 20.0, 'width': 20.0}
    assert 'ic_dimensions_mm' not in part and 'package_drawing' not in part
    assert 'Nominal' in part['dimension_reference']['notes']


def test_epm1270_blocks_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic', 'taxonomy_14': 'intel_altera',
            'taxonomy_15': 'epm1270t144c5n', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'bank map' in part['kicad_review_blocked']


def test_max_ii_order_and_pin_planner_guard():
    part = cad_review.load_yaml(cad_review.ROOT / 'parts_source' / EPM1270 / 'working.yaml')
    verify_ordered_masters(EPM1270, part, part['kicad'])
    for field in ('manufacturer', 'part_number_manufacturer', 'part_number_lcsc', 'part_number_jlcpcb',
                  'ic_function', 'taxonomy_5', 'kicad_assembly_note'):
        with pytest.raises(ValueError):
            verify_ordered_masters(EPM1270, dict(part, **{field: 'unverified'}), part['kicad'])


def test_stock_t144_banks_jtag_and_lands():
    # Lock the KiCad convention. Quartus is still required for board signoff.
    directory = cad_review.ROOT / 'parts' / EPM1270 / 'data/kicad'
    manifest = json.loads((directory / 'manifest.json').read_bytes())
    assert manifest['status'] == 'complete'
    files = {a['kind']: sx.parse((directory / a['file']).read_text('utf8')) for a in manifest['assets']}
    symbol, = sx.children(files['symbol'], 'symbol')
    units = [sx.children(u, 'pin') for u in sx.children(symbol, 'symbol')]
    assert [len(u) for u in units if u] == [78, 66]
    pins = {int(sx.value(p, 'number')): (sx.value(p, 'name'), p[1]) for u in units for p in u}
    pads = {int(p[1]): p for p in sx.children(files['machine_solder'], 'pad')}
    assert len(sx.children(files['machine_solder'], 'pad')) == 144
    assert pins.keys() == pads.keys() == set(range(1, 145))
    supplies = dict(VCCIO1=[9, 25], VCCIO2=[116, 136], VCCIO3=[82, 100], VCCIO4=[46, 64],
                    VCCINT=[19, 56, 90, 126], GNDINT=[17, 54, 92, 128], GNDIO=[10, 26, 47, 65, 83, 99, 115, 135])
    special = {n: (net, 'power_in') for net, numbers in supplies.items() for n in numbers}
    special.update({33: ('TMS', 'input'), 34: ('TDI', 'input'), 35: ('TCK', 'input'), 36: ('TDO', 'output')})
    suffix = {18: '/GCLK0', 20: '/GCLK1', 89: '/GCLK2', 91: '/GCLK3', 60: '/DEV_OE', 61: '/DEV_CLRn'}
    for n, pad in pads.items():
        side, i = divmod(n-1, 36)
        bank = (1, 4, 3, 2)[side]
        assert pins[n] == special.get(n, (f'IO{bank}_{n}' + suffix.get(n, ''), 'bidirectional'))
        u, edge = -8.75 + .5 * i, 10.6625
        pos = ((-edge, u), (u, edge), (edge, -u), (-u, -edge))[side]
        assert tuple(map(float, sx.child(pad, 'at')[1:3])) == pos
        assert tuple(map(float, sx.child(pad, 'size')[1:3])) == ((.3, 1.475) if side % 2 else (1.475, .3))
