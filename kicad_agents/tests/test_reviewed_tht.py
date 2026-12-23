"""Regression checks for the eight CAD review groups. No catalogue writes."""
import pytest
import yaml

from kicad_agents import kicad_library_agent as cad, kicad_sexpr as sx, reviewed_tht as th
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_reviewed import reviewed_masters


@pytest.fixture(scope='module')
def masters():
    try:
        return cad.Masters()
    except FileNotFoundError as exc:
        pytest.skip(str(exc))


def reviewed(suffix):
    key, = [key for key in reviewed_masters() if key.endswith(suffix)]
    return key


def rebuild(tmp_path, masters, key, status='complete'):
    part = yaml.safe_load((cad.ROOT / 'parts' / key / 'working.yaml').read_text(encoding='utf8'))
    add_kicad_details(part)
    directory = tmp_path / key
    directory.mkdir()
    (directory / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf8')
    manifest = cad.build_part(directory, masters, {})
    assert manifest['status'] == status, manifest['issues']
    assert cad.library_current(part, directory, masters, {})
    assets = {a['kind']: sx.parse((directory / 'data/kicad' / a['file']).read_text(encoding='utf8'))
              for a in manifest['assets']}
    return part, assets


def xy(item, field='at'):
    return tuple(map(float, sx.child(item, field)[1:3]))


@pytest.mark.parametrize('suffix', ['_lf347n', '_4n33m'])
def test_dip_preserves_copper_and_guards_master(tmp_path, masters, suffix):
    key = reviewed(suffix)
    pattern, count, source = th.spec(key)
    master = sx.parse(masters.footprint_path(source).read_text(encoding='utf8'))
    _, files = rebuild(tmp_path, masters, key)
    for kind in cad.KINDS[1:]:
        assert sx.children(files[kind], 'pad') == sx.children(master, 'pad')
        assert sx.children(files[kind], 'fp_rect') == sx.children(master, 'fp_rect')
    if count == 6:
        symbol, = sx.children(files['symbol'], 'symbol')
        unit, = sx.children(symbol, 'symbol')
        assert [sx.value(p, 'name') for p in sx.children(unit, 'pin')] == ['A', 'K', 'NC', 'E', 'C', 'B']
        assert all(abs(xy(p)[1]) > 6 for p in sx.children(symbol, 'property') if p[1] in ('Reference', 'Value'))
    sx.child(sx.children(master, 'pad')[0], 'drill')[1] = sx.Atom('1.2')
    with pytest.raises(ValueError, match='DIP pad layout'):
        th.footprint(master, key, pattern, source)


@pytest.mark.parametrize('count,width', [(14, 7.62), (40, 15.24)])
def test_socket_holes(tmp_path, masters, count, width):
    key = reviewed(f'_{count}_pin_{str(width).replace(".", "_")}_mm_row_spacing')
    _, files = rebuild(tmp_path, masters, key)
    pads = sx.children(files['machine_solder'], 'pad')
    assert len(pads) == count and {float(sx.value(p, 'drill')) for p in pads} == {1.0}
    assert {str(p[1]): xy(p) for p in pads if xy(p)[1] == 0} == {'1': (0, 0), str(count): (width, 0)}


@pytest.mark.parametrize('order,n,pitch,hole,left', [
    (19710, 16, 3.5, 1.4, -2.15), (19718, 24, 3.5, 1.4, -2.15),
    (17592, 17, 5, 1.3, -3), (17599, 24, 5, 1.3, -3)])
def test_terminal_drawing(tmp_path, masters, order, n, pitch, hole, left):
    key = reviewed(f'_4ucon_technology_{order}')
    assert th.spec(key[:-5] + str(order + 1)) is None
    part, files = rebuild(tmp_path, masters, key)
    fresh = {}
    for _ in range(2):
        th.connector_details(fresh, key, th.spec(key)[0], n, reviewed_masters()[key]['datasheet'])
    assert [item['file_source'] for item in fresh['file_copy']
            if item['file_destination'] == 'datasheet.pdf'] == [f'parts_source/{key}/datasheet.pdf']
    assert part['file_copy'] == fresh['file_copy']
    fp = files['machine_solder']
    pads = sx.children(fp, 'pad')
    assert pads == sx.children(files['hand_solder'], 'pad')
    assert not sx.children(fp, 'model') and pads[0][3] == 'rect'
    assert [xy(p) for p in pads] == [(i * pitch, 0) for i in range(n)]
    assert {float(sx.value(p, 'drill')) for p in pads} == {hole}
    rect, = [r for r in sx.children(fp, 'fp_rect') if sx.value(r, 'layer') == 'F.Fab']
    assert xy(rect, 'start')[0] == left
    assert xy(rect, 'end')[0] - left == pytest.approx(part['dimensions_mm']['length'])


@pytest.mark.parametrize('suffix,count', [('_triple_row_63_pin', 63), ('_right_angle_triple_row_9_pin', 9)])
def test_triple_row_numbering(tmp_path, masters, suffix, count):
    _, files = rebuild(tmp_path, masters, reviewed(suffix))
    fp = files['machine_solder']
    assert not sx.children(fp, 'model')
    pads = sx.children(fp, 'pad')
    assert len(pads) == count
    for i, pad in enumerate(pads):
        assert int(pad[1]) == i + 1
        assert xy(pad) == pytest.approx((i % 3 * 2.54, i // 3 * 2.54))
        assert float(sx.value(pad, 'drill')) == 1.02
    if count == 63:
        symbol, = sx.children(files['symbol'], 'symbol')
        units = sx.children(symbol, 'symbol')
        assert len(units) == 3
        for col, unit in enumerate(units):
            assert [int(sx.value(p, 'number')) for p in sx.children(unit, 'pin')] == list(range(col+1, 64, 3))


@pytest.mark.parametrize('suffix', ['_tps79318dbvr', '_l7912cv_dg', '_mbr20200ctg', '_se5218'])
def test_stock_land_patterns(tmp_path, masters, suffix):
    partial = suffix == '_se5218'
    key = ('electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218'
           if partial else reviewed(suffix))
    part, files = rebuild(tmp_path, masters, key, 'partial_approved' if partial else 'complete')
    assert ('symbol' in files) != partial
    for kind in cad.KINDS[1:]:
        name = part['kicad'][kind]
        assert name in (th.TO220, th.SOT, th.SOT + '_HandSoldering')
        master = sx.parse(masters.footprint_path(name).read_text(encoding='utf8'))
        assert sx.children(files[kind], 'pad') == sx.children(master, 'pad')
    assert not any(key.endswith('_si7211_b_00_iv') for key in reviewed_masters())


def test_optional_heatsink_stays_mountable(tmp_path, masters):
    key = 'electronic_heatsink_15_5_10_5_21_xsd_15_5_10_5_21'
    part, files = rebuild(tmp_path, masters, key, 'not_applicable')
    assert not files and part['pcb_mountable'] is True
    assert cad.cad_exempt(part, key) and not cad.non_pcb_item(part, key)
    part['kicad']['reason'] = 'unreviewed'
    assert not cad.cad_exempt(part, key)


@pytest.mark.parametrize('suffix', ['_cd4072be', '_cd4082be', '_cd4081be', '_tc7su04f_lf'])
def test_logic_text_and_missing_nc_pins(tmp_path, masters, suffix):
    _, files = rebuild(tmp_path, masters, reviewed(suffix))
    symbol, = sx.children(files['symbol'], 'symbol')
    fields = {p[1]: xy(p) for p in sx.children(symbol, 'property') if p[1] in ('Reference', 'Value')}
    assert fields['Reference'][1] >= 10.16 and fields['Value'][1] <= -10.16
    if suffix in ('_cd4072be', '_cd4082be'):
        pins = [p for unit in sx.children(symbol, 'symbol') for p in sx.children(unit, 'pin')]
        assert {int(sx.value(p, 'number')) for p in pins} == set(range(1, 15))
        assert {int(sx.value(p, 'number')) for p in pins if p[1] == 'no_connect'} == {6, 8}
