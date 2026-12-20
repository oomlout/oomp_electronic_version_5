from pathlib import Path

import pytest
import yaml

import action_dedupe_datasheets as dedupe


def record(root, name, owner=None, pdf=None, number='A'):
    folder = root / name
    folder.mkdir()
    data = {'taxonomy_1': 'electronic', 'part_number_manufacturer': number}
    if owner:
        data[dedupe.COMMON_WITH_KEY] = owner
    (folder / 'working.yaml').write_text(yaml.safe_dump(data), encoding='utf-8')
    if pdf is not None:
        (folder / 'datasheet.pdf').write_bytes(pdf)
    return folder


def test_snapshot_identity_local_pdf_and_invalid_owners(tmp_path, monkeypatch):
    monkeypatch.setattr(dedupe, 'PARTS_SOURCE_DIRECTORY', str(tmp_path))
    record(tmp_path, 'electronic_owner', pdf=b'pdf')
    folder = record(tmp_path, 'electronic_member', 'electronic_owner')
    snapshot = dedupe.pointer_snapshots(['electronic_member'])
    for _ in range(2):
        (folder / 'working.yaml').write_text('taxonomy_1: electronic\npart_number_manufacturer: A\n')
        dedupe.restore_pointer_snapshots(snapshot)
        assert yaml.safe_load((folder / 'working.yaml').read_text())[dedupe.COMMON_WITH_KEY] == 'electronic_owner'
    (folder / 'working.yaml').write_text('taxonomy_1: electronic\npart_number_manufacturer: A\noomp_datasheet_common_with: electronic_missing\n')
    dedupe.restore_pointer_snapshots(snapshot)
    assert yaml.safe_load((folder / 'working.yaml').read_text())[dedupe.COMMON_WITH_KEY] == 'electronic_owner'
    (folder / 'working.yaml').write_text('taxonomy_1: electronic\npart_number_manufacturer: B\n')
    dedupe.restore_pointer_snapshots(snapshot)
    assert dedupe.COMMON_WITH_KEY not in yaml.safe_load((folder / 'working.yaml').read_text())
    (folder / 'datasheet.pdf').write_bytes(b'new')
    dedupe.restore_pointer_snapshots(snapshot)
    assert dedupe.COMMON_WITH_KEY not in yaml.safe_load((folder / 'working.yaml').read_text())
    assert not dedupe.valid_common_owner('electronic_member', '../electronic_owner')
    assert not dedupe.valid_common_owner('electronic_owner', 'electronic_owner')
    assert not dedupe.valid_common_owner('electronic_member', 'electronic_missing')
    owner = tmp_path / 'electronic_owner' / 'working.yaml'
    owner.write_text('oomp_datasheet_common_with: electronic_member\n')
    assert not dedupe.valid_common_owner('electronic_member', 'electronic_owner')


def test_dedupe_repoints_dependents_before_owner_retirement(tmp_path, monkeypatch):
    monkeypatch.setattr(dedupe, 'PARTS_SOURCE_DIRECTORY', str(tmp_path))
    record(tmp_path, 'electronic_a', pdf=b'same')
    record(tmp_path, 'electronic_b', pdf=b'same')
    dependent = record(tmp_path, 'electronic_c', 'electronic_b')
    dedupe.deduplicate()
    assert not (tmp_path / 'electronic_b' / 'datasheet.pdf').exists()
    assert yaml.safe_load((dependent / 'working.yaml').read_text())[dedupe.COMMON_WITH_KEY] == 'electronic_a'
    assert dedupe.valid_common_owner('electronic_c', 'electronic_a')
