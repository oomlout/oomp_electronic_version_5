"""The Terra examples are executable, with no production library writes."""
import csv
import re

import pytest
import yaml

from kicad_agents import cad_custom as custom, cad_retry, cad_review as review
from kicad_agents import kicad_sexpr as sx
from working_oomp_populate_kicad_reviewed import reviewed_masters


def example(key):
    doc = (review.ROOT / 'kicad_agents/TERRA_CAD_RETRY.md').read_text(encoding='utf-8-sig')
    blocks = re.findall(r'\x60{3}yaml\n(.*?)\x60{3}', doc, re.S)
    return next(spec for spec in map(yaml.safe_load, blocks) if spec['id'] == key)


def test_bottom_view_and_common():
    spec = example('relay_example')
    pads = sx.children(custom.footprint(spec), 'pad')
    assert [str(p[1]) for p in pads] == ['1', '2', '3', '3', '4', '5', '']
    assert list(map(float, sx.child(pads[0], 'at')[1:])) == [4, -2]
    assert sx.child(pads[2], 'drill')[1] == 'oval'
    assert pads[-1][2] == 'np_thru_hole'
    spec['footprint']['common'][3] = 3
    with pytest.raises(ValueError, match='shared pad counts'):
        custom.footprint(spec)


def test_thermal_copper_has_no_solid_paste():
    spec = example('thermal_example')
    pads = sx.children(custom.footprint(spec), 'pad')
    assert [list(sx.child(p, 'layers')[1:]) for p in pads if not p[1]] == [['F.Paste']] * 2
    assert 'F.Paste' not in sx.child(next(p for p in pads if p[1] == '3'), 'layers')
    spec['symbol']['right'][0][0] = 1
    with pytest.raises(ValueError, match='repeated'):
        custom.symbol(spec)


@pytest.mark.parametrize('change', [
    dict(windows=[[0, 0, 1, 1], [0.2, 0, 1, 1]]),
    dict(windows=[[0, 0, 3, 2]]), dict(coverage_percent=70), dict(number=7)])
def test_thermal_errors(change):
    spec = example('thermal_example')
    spec['footprint']['thermal'].update(change)
    with pytest.raises(ValueError):
        custom.footprint(spec)


def test_lcx_registration_and_pin_types():
    key, = (k for k in reviewed_masters() if k.endswith('_74lcx245mtcx'))
    row = {**reviewed_masters()[key], 'allow_project_fallback': False}
    masters = review.cad.Masters()
    custom.check(key, row, masters)
    with pytest.raises(ValueError, match='Unregistered'):
        custom.check(key, dict(row, allow_project_fallback=True), masters)
    pins = {int(sx.value(p, 'number')): (sx.value(p, 'name'), p[1])
            for unit in sx.children(masters.symbol(row['symbol']), 'symbol')
            for p in sx.children(unit, 'pin')}
    assert pins == {1: ('T/~{R}', 'input'), 19: ('~{OE}', 'input'),
                    10: ('GND', 'power_in'), 20: ('VCC', 'power_in'),
                    **{i+2: (f'A{i}', 'bidirectional') for i in range(8)},
                    **{18-i: (f'B{i}', 'bidirectional') for i in range(8)}}


@pytest.mark.parametrize('suffix, names, types', [
    ('_sn75176bp', 'R ~{RE} DE D GND A B VCC',
     'output input input input power_in bidirectional bidirectional power_in'),
    ('_6n139m', 'NC A K NC GND VO VB VCC',
     'no_connect passive passive no_connect power_in open_collector passive power_in'),
    ('_sg3525ang', 'INV NI SYNC OSC CT RT DISCH SS COMP SHUTDOWN OUTA GND VC OUTB VCC VREF',
     'input input input output passive passive open_collector passive passive input '
     'output power_in power_in output power_in power_out'),
])
def test_dip_electrical_map(suffix, names, types):
    key, = (k for k in reviewed_masters() if k.endswith(suffix))
    row = reviewed_masters()[key]
    assert row['symbol'] == 'OOMP_Custom:' + key
    assert row['machine_solder'] == row['hand_solder'] == f'Package_DIP:DIP-{len(names.split())}_W7.62mm'
    master = review.cad.Masters().symbol(row['symbol'])
    pins = {int(sx.value(p, 'number')): (sx.value(p, 'name'), p[1])
            for u in sx.children(master, 'symbol') for p in sx.children(u, 'pin')}
    assert pins == dict(enumerate(zip(names.split(), types.split(), strict=True), start=1))


def test_retry_index_and_preserved_evidence():
    tasks = list(review.retry_rows(review.read_queue(review.QUEUE), review.RETRY))
    assert len(tasks) == 178
    assert {r['route'] for r in tasks} == set(review.ROUTES)
    task, = [r for r in tasks if r['id'].endswith('_74lcx245mtcx')]
    directory = review.ROOT / 'parts' / task['id']
    row = {**task, 'status': 'open'}
    assert task['result_evidence'] in cad_retry.capture(row, directory, 'complete', 'checked')['result_evidence']
    with pytest.raises(ValueError):
        cad_retry.capture(task, directory, 'complete', 'checked')


def test_b1_recheck_scope_and_previous_evidence():
    tasks = list(review.retry_rows(review.read_queue(review.QUEUE), review.RETRY))
    batch_ids = {r['id'] for r in csv.DictReader(
        (review.ROOT / 'queue/terra_cad_blocker_batches.csv').open(encoding='utf-8-sig', newline=''))
        if r['batch'] == 'B1'}
    assert batch_ids == cad_retry.B1_RECHECK_IDS and len(batch_ids) == 5
    for key in batch_ids:
        cad_retry.check_recheck_scope({'id': key, 'status': 'blocked'}, True)
        with pytest.raises(ValueError):
            cad_retry.check_recheck_scope({'id': key, 'status': 'blocked'}, False)
        for status in ('open', 'complete', 'partial_approved'):
            with pytest.raises(ValueError):
                cad_retry.check_recheck_scope({'id': key, 'status': status}, True)
    with pytest.raises(ValueError):
        cad_retry.check_recheck_scope({'id': 'unrelated', 'status': 'blocked'}, True)
    task = dict(next(r for r in tasks if r['id'] in batch_ids), status='blocked')
    directory = review.ROOT / 'parts' / task['id']
    result = cad_retry.capture(task, directory, 'blocked', 'New B1 evidence', recheck_b1=True)
    assert result['result_evidence'] == 'New B1 evidence Previous review: ' + task['result_evidence']
    with pytest.raises(ValueError):
        cad_retry.capture(task, directory, 'blocked', 'invalid\nevidence', recheck_b1=True)


@pytest.mark.parametrize('records', [
    'fit,a,x\nfit,a,y', 'fit,b,x', 'typo,a,x', 'fit,a, ', 'fit,a,x,complete'])
def test_bad_retry_list(tmp_path, records):
    path = tmp_path / 'retry.csv'
    path.write_text('route,id,next_check\n' + records)
    with pytest.raises(ValueError):
        list(review.retry_rows([{'id': 'a'}], path))


def test_continuation_uses_retry_order_after_five_and_at_end():
    ids = list('abcdefg')
    rows = [{'id': key, 'status': 'open'} for key in reversed(ids + ['unrelated'])]
    for row in rows:
        if row['id'] in ids[:5]:
            row['status'] = 'blocked' if row['id'] == 'b' else 'complete'
    message = cad_retry.continuation(rows, ids)
    assert 'Open retries 2 | Next ID f\n' in message
    assert '--next 1' in message
    for row in rows:
        if row['id'] in ids[-2:]:
            row['status'] = 'partial_approved'
    message = cad_retry.continuation(rows, ids)
    assert 'No open retries' in message and '--verify' in message and '--next' not in message


def test_preserve_other_review(tmp_path):
    path = tmp_path / 'queue.csv'
    path.write_bytes(b'id,status\r\na,open\r\n')
    snapshot = path.read_bytes()
    cad_retry.save(path, snapshot, [{'id': 'a', 'status': 'blocked'}])
    with pytest.raises(ValueError, match='changed'):
        cad_retry.save(path, snapshot, [{'id': 'a', 'status': 'complete'}])
    assert review.read_queue(path)[0]['status'] == 'blocked'

