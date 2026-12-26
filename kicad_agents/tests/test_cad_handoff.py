import json
import pytest
from kicad_agents import cad_handoff as h


def test_research_assignments():
    rows = h.batches.work(h.review.read_queue(h.review.QUEUE))
    for i, row in enumerate(rows):
        row['state'] = ('complete', 'pending', 'held')[i % 3]
    work = h.batches.research_shards(rows, 20)
    assert len(work) == 20
    assert [r['id'] for group in work.values() for r in group] == [
        r['id'] for r in rows if r['state'] != 'complete']
    assert max(map(len, work.values())) - min(map(len, work.values())) <= 1
    assert h.batches.research_shards(rows[:1], 20) == {}
    assert list(h.batches.research_shards(rows[:2], 20)) == ['agent_01']
    with pytest.raises(ValueError):
        h.batches.research_shards(rows + [rows[1]], 20)
    for invalid in (0, 21):
        with pytest.raises(ValueError):
            h.batches.research_shards(rows, invalid)


@pytest.mark.parametrize('data', ['{}', '{"part":"a","part":"b"}', '{"id":"a\\nb"}',
                                  '{"id":"Previous review: x"}', '{"id":false}'])
def test_invalid(data, tmp_path):
    p = tmp_path/'bad.json'
    p.write_text(data)
    with pytest.raises(ValueError):
        h.load_reports([p])


def test_unknown_and_overlap(tmp_path):
    path = tmp_path/'example.json'
    path.write_text(json.dumps(dict(unknown='technical report')))
    with pytest.raises(ValueError, match='Overlapping'):
        h.load_reports([path, path])
    with pytest.raises(ValueError, match='Outside'):
        h.index(h.review.read_queue(h.review.QUEUE), h.load_reports([path]))


def test_confirm_one(tmp_path, monkeypatch):
    rows = h.review.read_queue(h.review.QUEUE)
    key = next(iter(h.batches.assignments()))
    row = next(r for r in rows if r['id'] == key)
    row.update(status='blocked', result_evidence='original', **dict.fromkeys(h.review.KINDS, ''))
    path = tmp_path/'queue.csv'
    path.touch()
    h.cad_retry.save(path, b'', rows)
    monkeypatch.setattr(h.review, 'QUEUE', path)
    monkeypatch.setattr(h.review, 'ROOT', tmp_path)
    source = tmp_path/'parts_source'/key/'working.yaml'
    source.parent.mkdir(parents=True)
    source.write_text('{}')
    manifest = tmp_path/'parts'/key/'data/kicad/manifest.json'
    manifest.parent.mkdir(parents=True)
    manifest.write_text('{"assets":[]}')
    monkeypatch.setattr(h.review.cad, 'project_candidates', lambda p: {})
    monkeypatch.setattr(h.review, 'verify', lambda *args: [])
    proposal = {key: 'Need numbered view of this option'}
    before = path.read_bytes()
    token = h.record(key, proposal)['token']
    assert path.read_bytes() == before
    with pytest.raises(ValueError, match='changed'):
        h.record(key, {key: 'different findings'}, token)
    source.write_text('edited: true')
    with pytest.raises(ValueError, match='changed'):
        h.record(key, proposal, token)
    token = h.record(key, proposal)['token']
    assert h.record(key, proposal, token)['saved']
    with pytest.raises(ValueError):
        h.record(key, proposal, token)
    current = h.review.read_queue(path)
    assert [a['id'] for a,b in zip(rows, current, strict=True) if a != b] == [key]
    assert next(r for r in current if r['id'] == key)['result_evidence'].endswith('Previous review: original')
