"""Isolated checks. No catalogue build, remote access or Git commands."""
import os
from pathlib import Path

import pytest

import action_make_all
from action_make_all_no_render import arguments
from kicad_agents import build_checkpoints as checkpoints
from working_action import defer_render_action


def test_launcher_defaults_and_single_part():
    assert arguments([]) == ['--no-render', '--sync-every', '250']
    assert arguments(['--sync-every', '0'])[-2:] == ['--sync-every', '0']
    for args in (['--part', 'electronic_fixture'], ['--part=electronic_fixture']):
        assert arguments(args) == ['--no-render', *args]


def test_render_switch_is_temporary_even_on_failure(monkeypatch):
    monkeypatch.delenv('_OOMP_DEFER_3D', raising=False)
    mat = {'file_python': 'kicad_agents/mat_render_action.py'}

    def fake_build(no_render, sync_every):
        assert no_render and not sync_every
        assert os.environ['_OOMP_DEFER_3D'] == '1'
        assert defer_render_action(mat)
        assert not defer_render_action({'file_python': 'kicad_agents/engineering_action.py'})
        assert not defer_render_action({'file_python': 'kicad_agents/kicad_render_action.py'})
        raise RuntimeError('fixture')

    monkeypatch.setattr(action_make_all, '_build', fake_build)
    with pytest.raises(RuntimeError, match='fixture'):
        action_make_all.main(no_render=True)
    assert '_OOMP_DEFER_3D' not in os.environ
    assert not defer_render_action(mat)


@pytest.fixture
def sync(tmp_path, monkeypatch):
    (tmp_path / 'action_commit_in_stages.ps1').touch()
    monkeypatch.setattr(checkpoints.shutil, 'which', lambda name: 'mock-shell')
    monkeypatch.setattr(checkpoints.Checkpoints, '_git', lambda *args: b'main\n')
    calls = []

    def upload(args, cwd, check):
        assert cwd == tmp_path and check and args[0] == 'mock-shell'
        assert args[-2:] == ['-ExpectedBranch', 'main']
        manifest = Path(args[args.index('-PathsFile') + 1])
        calls.append(manifest.read_text(encoding='utf-8').splitlines())

    monkeypatch.setattr(checkpoints.subprocess, 'run', upload)
    return checkpoints.Checkpoints(tmp_path, 250), calls


@pytest.mark.parametrize('extra', [0, 1])
def test_completed_parts_then_shared_files(sync, extra, monkeypatch):
    publisher, calls = sync

    def changed(paths):
        for path in paths:
            if path.startswith('parts/'):
                for name in ('README.md', 'working_manual.yaml', 'data/drawings/a4.pdf',
                             'data/display_render/render.png', 'data/intake_render/mat.png',
                             'data/kicad/kicad_footprint_machine_solder_3d.png'):
                    yield f'{path}/{name}'
            elif path == 'navigation':
                yield 'navigation/README.md'
                yield 'navigation/notes.txt'
            else:
                yield path

    monkeypatch.setattr(publisher, '_changed', changed)
    for i in range(249):
        publisher.completed(f'electronic_{i}')
    assert not calls
    publisher.completed('mechanical_fixture')
    assert len(calls) == 1 and len(calls[0]) == 750
    assert 'parts/mechanical_fixture/data/drawings/a4.pdf' in calls[0]
    assert 'parts_source/electronic_0/working.yaml' in calls[0]
    if extra:
        publisher.completed('electronic_last')
    publisher.finish(['helper/documentation.md'])
    assert len(calls) == publisher.count == 2
    assert ('parts/electronic_last/README.md' in calls[1]) == bool(extra)
    assert not set(calls[0]).intersection(calls[1])
    assert 'navigation/README.md' in calls[1] and 'navigation/notes.txt' not in calls[1]
    assert 'helper/documentation.md' in calls[1] and 'report/drawing_coverage.csv' in calls[1]


def test_failed_push_keeps_pending_ids(sync, monkeypatch):
    publisher, _ = sync
    publisher.interval = 1
    monkeypatch.setattr(publisher, '_changed', lambda paths: [])

    def fail(*args, **kwargs):
        raise RuntimeError('offline')

    monkeypatch.setattr(checkpoints.subprocess, 'run', fail)
    with pytest.raises(RuntimeError, match='offline'):
        publisher.completed('electronic_one')
    assert publisher.pending == ['electronic_one'] and publisher.count == 0
