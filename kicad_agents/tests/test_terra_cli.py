"""Exercise both Make All CLI branches with isolated, stubbed heavy stages."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
import yaml


def test_summary_keeps_full_reviews_off_console(tmp_path, monkeypatch, capsys):
    from kicad_agents import run_error_report as report
    log = tmp_path / 'run.log'
    errors = tmp_path / 'errors.txt'
    monkeypatch.setenv('_OOMP_MAKE_ALL_LOG_PATH', str(log))
    monkeypatch.setattr(report, 'run_error_log_path', lambda: errors)
    reviews = [{'id': f'led_{i}', 'reason': 'missing footprint'} for i in range(678)]
    failure = {'id': 'bad_led', 'reason': 'long exception\n' + 'x' * 3000}
    summary = report.append_run_summary('full', ['ok'], [failure], reviews=reviews)
    console = capsys.readouterr().out
    assert len(console) < 1000 and '678' in console and 'bad_led' in console
    assert 'led_677' not in console and 'Run summary: {' not in console
    assert json.loads(log.with_suffix('.summary.json').read_text()) == summary
    assert json.loads(errors.read_text().split('Run summary: ')[1]) == summary
    assert summary['reviews'] == reviews and summary['failed'] == [failure]


@pytest.mark.parametrize('branch', ['full', 'exact'])
def test_outer_logging_wrapper_preserves_failure_and_traceback(tmp_path, branch):
    """Run the real parent and child processes without touching the catalogue."""
    source = Path(__file__).resolve().parents[2] / 'action_make_all.py'
    shutil.copy2(source, tmp_path / 'action_make_all.py')
    (tmp_path / 'kicad_agents').mkdir()
    shutil.copy2(source.parent / 'kicad_agents/run_error_report.py', tmp_path / 'kicad_agents')
    (tmp_path / 'working.py').write_text(
        "def run(**kwargs):\n    raise RuntimeError('isolated full failure')\n",
        encoding='utf-8',
    )
    (tmp_path / 'action_generate.py').write_text(
        "def generate(*args, **kwargs):\n    raise RuntimeError('isolated exact failure')\n",
        encoding='utf-8',
    )
    args = [sys.executable, str(tmp_path / 'action_make_all.py')]
    if branch == 'exact':
        args.extend(['--part', 'fixture', '--defer-kicad-package', '--defer-navigation'])
    env = os.environ.copy()
    env.pop('_OOMP_MAKE_ALL_LOG_CHILD', None)
    env.pop('_OOMP_MAKE_ALL_LOG_PATH', None)
    result = subprocess.run(args, cwd=tmp_path, env=env, capture_output=True, text=True)
    assert result.returncode != 0
    logs = list((tmp_path / 'logs/action_make_all').glob('*.log'))
    assert len(logs) == 1
    log = logs[0].read_text(encoding='utf-8')
    assert 'Traceback (most recent call last)' in log
    assert f'isolated {branch} failure' in log
    assert f'Exit code: {result.returncode}' in log
    assert f'isolated {branch} failure' in result.stdout


@pytest.mark.parametrize('branch', ['full', 'exact'])
def test_make_all_cli_propagates_failed_part(tmp_path, branch):
    root = tmp_path / 'fixture'
    parts = root / 'parts'
    parts.mkdir(parents=True)
    for name in ('a_good', 'b_bad', 'c_later'):
        folder = parts / name
        folder.mkdir()
        (folder / 'working.yaml').write_text(yaml.safe_dump({
            'oomlout_corel_roboclick_1': {'actions': [{'command': 'fixture', 'file_python': 'child.py'}]},
            'oomlout_corel_roboclick_2': {'actions': [{'command': 'web'}]},
        }, sort_keys=False))
    (parts / 'b_bad' / 'stale.txt').write_text('old output')
    script = r'''
import os, runpy, sys, types
from pathlib import Path
import oomlout_roboclick as robo
import action_regenerate_all as exact
import working_action
from kicad_agents import run_error_report as report
root = Path(sys.argv[1]); branch = sys.argv[2]
report.run_error_log_path = lambda: root / 'errors.txt'
exact.REPOSITORY_ROOT = root
robo.build_action_lookup = lambda **kw: {}
def action(**kw):
    folder = Path(kw['directory']); cmd = kw['action']['command']
    if cmd == 'fixture' and folder.name == 'b_bad': return 'exit_no_tab'
    if cmd == 'web': (folder / 'web.yaml').write_text('generated')
    return ''
robo.run_action = action
def jobs(**kw):
    folder = kw['folder']
    return [{'mode': 'test', 'folder': folder, 'workings': {'test': {}}, 'directory_absolute': folder}]
robo._build_folder_mode_jobs = jobs
def single(**job):
    folder = job['folder']
    result = robo.run_action(directory=folder, action={'command': 'fixture', 'file_python': 'child.py'})
    if result: return result
    return robo.run_action(directory=folder, action={'command': 'web'})
robo.run_single = single
working = types.ModuleType('working')
working.run = lambda **kw: working_action.run_checked_folders(root / 'parts', mode='all')
sys.modules['working'] = working
generate = types.ModuleType('action_generate')
generate.generate = lambda part_id, **kw: exact.run_actions(exact_part_id=part_id)
sys.modules['action_generate'] = generate
sys.argv = ['action_make_all.py'] + (['--part', 'b_bad', '--defer-kicad-package', '--defer-navigation'] if branch == 'exact' else [])
os.environ['_OOMP_MAKE_ALL_LOG_CHILD'] = '1'
os.environ['_OOMP_MAKE_ALL_LOG_PATH'] = str(root / 'run.log')
runpy.run_path('action_make_all.py', run_name='__main__')
'''
    result = subprocess.run([sys.executable, '-c', script, str(root), branch],
                            cwd=Path(__file__).resolve().parents[2], capture_output=True, text=True,
                            env=os.environ.copy())
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'Part build summary' in result.stdout
    assert 'Retry with python action_make_all.py --part b_bad' in result.stdout
    assert 'Run summary: {' not in result.stdout
    assert 'PartBuildFailures' not in result.stderr
    summary = json.loads((root / 'errors.txt').read_text().split('Run summary: ')[-1])
    assert summary['retry_ids'] == ['b_bad']
    assert not (parts / 'b_bad' / 'web.yaml').exists()
    if branch == 'full':
        assert (parts / 'c_later' / 'web.yaml').is_file()
        final = json.loads((root / 'run.summary.json').read_text())
        assert final['retry_ids'] == ['b_bad']
        assert final['build']['failed_stage'] == 'components'
        assert final['build']['completed'] == {}


def test_kicad_library_cli_exits_nonzero_with_stale_output(tmp_path):
    part = tmp_path / 'electronic_bad'
    out = part / 'data' / 'kicad'
    out.mkdir(parents=True)
    (out / 'manifest.yaml').write_text('status: complete\n')
    (part / 'working.yaml').write_text(yaml.safe_dump({
        'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'header_oobb',
        'pcb_mountable': True,
        'kicad': {'applicability': 'not_applicable', 'reason': 'invalid for PCB header'},
    }))
    script = r'''
import runpy, sys
from pathlib import Path
from kicad_agents import run_error_report
error_path = Path(sys.argv[2])
run_error_report.run_error_log_path = lambda: error_path
sys.argv = ['kicad_library_agent.py', '--part', sys.argv[1]]
runpy.run_path('kicad_agents/kicad_library_agent.py', run_name='__main__')
'''
    error_log = tmp_path / 'errors.txt'
    result = subprocess.run([sys.executable, '-c', script, str(part), str(error_log)],
                            cwd=Path(__file__).resolve().parents[2], capture_output=True, text=True)
    assert result.returncode != 0
    assert 'not_applicable' in error_log.read_text(encoding='utf8')
    assert (out / 'manifest.yaml').read_text() == 'status: complete\n'
