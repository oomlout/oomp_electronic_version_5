"""Read-only triage tests. No catalogue or installed masters required."""
import hashlib
import json
from types import SimpleNamespace

import pytest

from kicad_agents import cad_review as review


@pytest.mark.parametrize('line', ['x,open\nx,blocked', '../x,open', 'x,approved'])
def test_corrupt_queue_is_rejected(tmp_path, line):
    path = tmp_path / 'review.csv'
    path.write_text('id,status\n' + line, encoding='utf-8-sig')
    with pytest.raises(ValueError):
        review.read_queue(path)


def test_filters_obey_status_and_ic_taxonomy(tmp_path, monkeypatch, capsys):
    path = tmp_path / 'review.csv'
    path.write_text(
        'id,status,family,result_evidence,symbol,machine_solder,hand_solder\n'
        'one,blocked,ic/timer,"silkscreen, courtyard",Timer:Example,,\n'
        'two,blocked,ic/timer,silkscreen,,,\n'
        'three,open,connector/header,,,,\n', encoding='utf-8-sig')
    monkeypatch.setattr(review, 'QUEUE', path)
    monkeypatch.setattr(review, 'ROOT', tmp_path)
    for key, package in [('one', 'soic_8'), ('two', 'soic_8_ep')]:
        folder = tmp_path / 'parts_source' / key
        folder.mkdir(parents=True)
        (folder / 'working.yaml').write_text(f'taxonomy_2: ic\ntaxonomy_5: {package}\n')
    assert review.main(['--status', 'blocked', '--package', 'soic_8', '--topic', 'silk', '--list']) == 0
    output = capsys.readouterr().out
    assert 'Selected 1 of 3' in output and 'blocked one' in output and 'courtyard 1' in output
    assert review.main(['--topic', 'retained', '--list']) == 0
    assert 'Selected 1 of 3' in capsys.readouterr().out
    assert review.main([]) == 0
    assert 'open three' in capsys.readouterr().out
    assert not (tmp_path / 'parts').exists()


@pytest.fixture
def record(tmp_path):
    output = tmp_path / 'data/kicad'
    output.mkdir(parents=True)
    part = {'kicad': {'symbol': 'Device:R', 'allow_project_fallback': False}}
    (tmp_path / 'working.yaml').write_text(json.dumps(part))
    asset = output / 'fixture.kicad_sym'
    asset.write_bytes(b'example')
    manifest = {'oomp_id': 'test', 'status': 'needs_review', 'assets': [{
        'kind': 'symbol', 'source': 'Device:R', 'file': asset.name,
        'sha256': hashlib.sha256(asset.read_bytes()).hexdigest(),
    }]}
    for suffix in ('yaml', 'json'):
        (output / f'manifest.{suffix}').write_text(json.dumps(manifest))
    row = dict(id='test', status='blocked', symbol='Device:R', machine_solder='', hand_solder='',
               result_evidence='Missing drawing', fallback_disabled_at_start='yes')
    return row, tmp_path, part, None, {}, {}


def test_blocked_retained_asset_and_changed_bytes(record, monkeypatch):
    monkeypatch.setattr(review.cad, 'select_sources', lambda part, *a: (part['kicad'], []))
    assert review.verify(*record) == []
    asset = record[1] / 'data/kicad/fixture.kicad_sym'
    asset.write_bytes(b'changed')
    assert review.verify(*record) == ['missing or changed symbol']
    assert asset.read_bytes() == b'changed'
    monkeypatch.setattr(review.cad, 'select_sources', lambda *a: ({}, []))
    assert 'retained asset conflicts' in ' '.join(review.verify(*record))


def test_reviewed_conflicts_and_lost_restrictions(record, monkeypatch):
    monkeypatch.setattr(review.cad, 'select_sources', lambda part, *a: (part['kicad'], []))
    record[5]['test'] = {}
    record[2]['kicad']['allow_project_fallback'] = True
    record[0]['result_evidence'] = ''
    issues = review.verify(*record)
    assert 'missing result evidence' in issues
    assert 'reviewed master registry conflict' in issues
    assert 'source and working selections differ' in issues
    assert 'original fallback restriction missing' in issues


def test_new_master_cannot_silently_bypass_hold(record, monkeypatch):
    row, folder, part, _, candidates, registry = record
    monkeypatch.setattr(review.cad, 'select_sources', lambda *a: (
        {'symbol': 'Device:R', 'machine_solder': 'Example:New'}, []))
    masters = SimpleNamespace(footprint_path=lambda name: None)
    assert review.verify(row, folder, part, masters, candidates, registry) == []
    masters.footprint_path = lambda name: folder / 'new.kicad_mod'
    assert review.verify(row, folder, part, masters, candidates, registry) == [
        'blocked rebuild could add machine_solder from Example:New']


def test_complete_requires_current_library_and_complete_manifest(record, monkeypatch):
    monkeypatch.setattr(review.cad, 'library_current', lambda *a: False)
    record[0]['status'] = 'pilot_complete'
    issues = review.verify(*record)
    assert 'expected complete, found needs_review' in issues
    assert 'library_current failed' in issues
