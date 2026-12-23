"""Simulate the entire recheck without touching the live queue."""
import sys

import pytest

from kicad_agents import cad_batches as batches, cad_retry, cad_review as review


def initial():
    rows = review.read_queue(review.QUEUE)
    scope = batches.assignments()
    for r in rows:
        if r['id'] in scope:
            r.update(status='blocked', result_evidence='earlier evidence')
    return rows


def test_post_b1_exact_scope_and_resume():
    rows = initial()
    work = batches.work(rows)
    assert batches.summary(work) == dict(total=143, pending=143, held=0)
    assert set(r['batch'] for r in work) == set(batches.ORDER)
    assert set(r['id'] for r in work).isdisjoint(cad_retry.B1_RECHECK_IDS)
    lookup = {r['id']: r for r in rows}
    for i, r in enumerate(work):
        batches.check_scope(r, r['batch'])
        old = lookup[r['id']]
        old.update(status='complete' if i % 2 else 'blocked',
                   result_evidence=batches.marker(r['batch']) + 'new Previous review: earlier evidence')
        with pytest.raises(ValueError):
            batches.check_scope(old, r['batch'])
    assert batches.summary(batches.work(rows)) == dict(total=143, pending=0, held=72, complete=71)
    assert batches.summary(batches.work(rows, 'B2'))['total'] == 3


def test_bad_scope_or_membership(tmp_path):
    r = batches.work(initial())[0]
    for bad in ('B1', 'B3', 'all', ''):
        with pytest.raises(ValueError):
            batches.check_scope(r, bad)
    for status in ('open', 'complete', 'partial_approved', 'not_applicable'):
        with pytest.raises(ValueError):
            batches.check_scope(dict(r, status=status), 'B2')
    with pytest.raises(ValueError):
        batches.check_scope(dict(r, id=next(iter(cad_retry.B1_RECHECK_IDS))), 'B2')
    path = tmp_path / 'fake.csv'
    path.write_text('batch,id\nB2,unlisted\n')
    with pytest.raises(ValueError, match='assignments'):
        batches.assignments(path)


def test_record_one_held_outcome_and_resume(tmp_path, monkeypatch):
    rows = initial()
    target = batches.work(rows)[0]
    key = target['id']
    path = tmp_path / 'queue.csv'
    path.write_bytes(b'')
    cad_retry.save(path, b'', rows)
    monkeypatch.setattr(review, 'QUEUE', path)
    # Simulate the manifest so the test remains usable after a successful real promotion.
    monkeypatch.setattr(review, 'ROOT', tmp_path)
    output = tmp_path / 'parts' / key / 'data/kicad'
    output.mkdir(parents=True)
    (output / 'manifest.json').write_text('{"assets":[]}')
    monkeypatch.setattr(review, 'load_yaml', lambda p: {})
    monkeypatch.setattr(review, 'verify', lambda *args: [])
    monkeypatch.setattr(review.cad, 'project_candidates', lambda p: {})
    row = next(r for r in rows if r['id'] == key)
    row.update(dict.fromkeys(review.KINDS, ''))
    cad_retry.save(path, path.read_bytes(), rows)
    args = ['cad_retry', key, 'blocked', 'New evidence', '--recheck-batch', target['batch']]
    monkeypatch.setattr(sys, 'argv', args)
    cad_retry.main()
    assert review.read_queue(path) == rows
    args.append('--save')
    cad_retry.main()
    current = review.read_queue(path)
    assert batches.summary(batches.work(current))['pending'] == 142
    assert [r for r in current if r['id'] != key] == [r for r in rows if r['id'] != key]
    assert next(r for r in current if r['id'] == key)['result_evidence'].endswith(
        'New evidence Previous review: earlier evidence')
    with pytest.raises(SystemExit):
        cad_retry.main()


def test_order_matches_are_leads_only(tmp_path, monkeypatch):
    monkeypatch.setattr(review, 'load_yaml', lambda p: {})
    path = tmp_path / 'orders.csv'
    path.write_text('oomp_id,mpn,lcsc,private\n,ABC-1,C000,secret\n,ABC-12,,other\npart,ABC-2,,x\n')
    hits = list(batches.order_leads([dict(id='part', mpn='abc-1', lcsc='C123')], path))
    assert hits == [dict(id='part', line=2, matches=['mpn'], conflicts=['lcsc']),
                    dict(id='part', line=4, matches=['id'], conflicts=['mpn'])]
