from pathlib import Path
import hashlib
import json

import pytest

from kicad_agents import intake_mat_render, intake_render, mat_render_action, zcode_part_assets


def test_new_intake_retries_failed_mat_without_touching_old_renders(tmp_path, monkeypatch):
    folder = tmp_path / 'new'
    studio = folder / 'data/display_render/render.png'
    calls = []

    def render(working, report, directory):
        studio.parent.mkdir(parents=True, exist_ok=True)
        studio.write_bytes(b'studio')
        (studio.parent / 'manifest.json').write_text('{}')
        working['display_render'] = {'image': 'data/display_render/render.png'}
        return {'status': 'detailed'}

    def mat(directory):
        calls.append(Path(directory))
        if len(calls) == 1:
            raise RuntimeError('temporary render failure')

    monkeypatch.setattr(intake_render, 'run', render)
    monkeypatch.setattr(mat_render_action, 'build', mat)
    working = {}
    with pytest.raises(RuntimeError, match='temporary render failure'):
        zcode_part_assets.render_intake_with_mat(working, {}, folder)
    assert (folder / 'data/.new-intake-mat-pending').is_file()
    result = zcode_part_assets.render_intake_with_mat(working, {}, folder)
    assert result['mat_image'] == 'data/display_render/mat.png'
    assert not (folder / 'data/.new-intake-mat-pending').exists()
    assert len(calls) == 2


def test_provisional_mat_freshness_checks_model_and_studio(tmp_path, monkeypatch):
    folder = tmp_path / 'data/intake_render'
    model = tmp_path / 'data/kicad_models/example.step'
    folder.mkdir(parents=True)
    model.parent.mkdir(parents=True)
    model.write_bytes(b'model')
    (folder / 'render.png').write_bytes(b'studio')
    (folder / 'mat.png').write_bytes(b'mat')
    (folder / 'mat_preview.webp').write_bytes(b'preview')
    sha = lambda value: hashlib.sha256(value).hexdigest()
    (folder / 'manifest.json').write_text(json.dumps({'source_model': 'kicad_models/example.step',
        'source_model_sha256': sha(b'model'), 'artifacts': {'render.png': sha(b'studio')}}))
    (folder / 'mat_manifest.json').write_text(json.dumps({'inputs': {'test': True},
        'artifacts': {'mat.png': sha(b'mat'), 'mat_preview.webp': sha(b'preview')}}))
    monkeypatch.setattr(intake_mat_render, 'inputs', lambda *args: {'test': True})
    assert intake_mat_render.current(folder, False)
    model.write_bytes(b'changed')
    assert not intake_mat_render.current(folder, False)
    model.write_bytes(b'model')
    (folder / 'render.png').write_bytes(b'changed')
    assert not intake_mat_render.current(folder, False)


def test_provisional_intake_retries_and_builds_existing_render(tmp_path, monkeypatch):
    folder = tmp_path / 'new'
    studio = folder / 'data/intake_render/render.png'
    calls = []

    def render(*args):
        studio.parent.mkdir(parents=True, exist_ok=True)
        studio.write_bytes(b'provisional')
        return {'status': 'placeholder', 'image': 'data/intake_render/render.png'}

    def mat(directory, part):
        calls.append(directory)
        if len(calls) == 1:
            raise RuntimeError('temporary mat failure')

    monkeypatch.setattr(intake_render, 'run', render)
    monkeypatch.setattr(intake_mat_render, 'build', mat)
    with pytest.raises(RuntimeError, match='temporary mat failure'):
        zcode_part_assets.render_intake_with_mat({}, {}, folder)
    assert (folder / 'data/.new-intake-mat-pending').is_file()
    result = zcode_part_assets.render_intake_with_mat({}, {}, folder)
    assert result['mat_image'] == 'data/intake_render/mat.png'
    assert not (folder / 'data/.new-intake-mat-pending').exists()
    assert len(calls) == 2

    old = tmp_path / 'old'
    old_studio = old / 'data/intake_render/render.png'
    old_studio.parent.mkdir(parents=True)
    old_studio.write_bytes(b'old provisional')
    monkeypatch.setattr(intake_render, 'run', lambda *args: {'status': 'placeholder'})
    assert zcode_part_assets.render_intake_with_mat({}, {}, old)['mat_image'] == 'data/intake_render/mat.png'
    assert len(calls) == 3

    legacy = tmp_path / 'legacy'
    monkeypatch.setattr(intake_render, 'run', lambda *args: {'status': 'detailed_existing'})
    assert 'mat_image' not in zcode_part_assets.render_intake_with_mat({'model_3d': {'image': 'old.png'}}, {}, legacy)
    assert not (legacy / 'data/.new-intake-mat-pending').exists()

    old = tmp_path / 'old'
    old_studio = old / 'data/display_render/render.png'
    old_studio.parent.mkdir(parents=True)
    old_studio.write_bytes(b'old studio')
    monkeypatch.setattr(intake_render, 'run', lambda *args: {'status': 'detailed_existing'})
    result = zcode_part_assets.render_intake_with_mat({'display_render': {'image': 'old'}}, {}, old)
    assert 'mat_image' not in result
    assert len(calls) == 3


def test_existing_reviewed_studio_gets_mat(tmp_path, monkeypatch):
    folder = tmp_path / 'existing'
    studio = folder / 'data/display_render'
    studio.mkdir(parents=True)
    (studio / 'render.png').write_bytes(b'studio')
    (studio / 'manifest.json').write_text('{}')
    calls = []
    monkeypatch.setattr(intake_render, 'run', lambda *args: {'status': 'detailed'})
    monkeypatch.setattr(mat_render_action, 'build', lambda directory: calls.append(directory))
    result = zcode_part_assets.render_intake_with_mat({'display_render': {'image': 'data/display_render/render.png'}}, {}, folder)
    assert result['mat_image'] == 'data/display_render/mat.png'
    assert calls == [folder]
