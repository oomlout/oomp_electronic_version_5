import json
from pathlib import Path

import pytest
import yaml

import working_action
from kicad_agents import kicad_library_agent as lib


def test_non_pcb_header_and_conflicts(tmp_path):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'header_oobb',
            'pcb_mountable': False, 'kicad': {'applicability': 'not_applicable', 'reason': 'Prepared cable.'}}
    def write():
        (tmp_path / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    write()
    result = lib.build_part(tmp_path)
    assert result['status'] == 'not_applicable' and result['assets'] == []
    assert json.loads((tmp_path / 'data/kicad/manifest.json').read_text()) == yaml.safe_load((tmp_path / 'data/kicad/manifest.yaml').read_text())
    part['pcb_mountable'] = True
    write()
    with pytest.raises(ValueError): lib.build_part(tmp_path)
    part['pcb_mountable'] = False
    part['kicad']['reason'] = '  '
    write()
    with pytest.raises(ValueError): lib.build_part(tmp_path)
    part['kicad']['reason'] = 'Prepared cable.'
    write()
    (tmp_path / 'data/kicad/old.kicad_sym').write_text('old')
    with pytest.raises(ValueError): lib.build_part(tmp_path)


@pytest.mark.parametrize('taxonomy_5,role', [('crimp', ''), ('housing', ''), ('panel_mount', 'panel_mount_socket')])
def test_existing_non_pcb_families(tmp_path, taxonomy_5, role):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_5': taxonomy_5,
            'component_role': role, 'pcb_mountable': False,
            'kicad': {'applicability': 'not_applicable', 'reason': 'No PCB mounting.'}}
    (tmp_path / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    assert lib.build_part(tmp_path)['status'] == 'not_applicable'


def test_checked_folder_continues_and_reports(tmp_path, monkeypatch):
    import oomlout_roboclick as robo
    from kicad_agents import run_error_report
    for name in ('a_good', 'b_bad', 'c_good'):
        folder = tmp_path / name
        folder.mkdir()
        (folder / 'working.yaml').write_text('test: true')
    visited = []
    monkeypatch.setattr(robo, '_build_folder_mode_jobs', lambda **kw: [{'mode': 'web', 'folder': kw['folder'], 'workings': {'web': {}}, 'directory_absolute': kw['folder']}])
    def run(**job):
        visited.append(Path(job['folder']).name)
        return 'exit' if visited[-1] == 'b_bad' else ''
    monkeypatch.setattr(robo, 'run_single', run)
    monkeypatch.setattr(run_error_report, 'run_error_log_path', lambda: tmp_path / 'errors.txt')
    with pytest.raises(RuntimeError): working_action.run_checked_folders(tmp_path, mode='all')
    assert visited == ['a_good', 'b_bad', 'c_good']
    assert 'b_bad' in (tmp_path / 'errors.txt').read_text()


def test_redirect_requires_local_defined_target(tmp_path):
    old = tmp_path / 'old'
    old.mkdir()
    target = tmp_path / 'electronic_connector_jst_ph_test'
    target.mkdir()
    (old / 'README.md').write_text('# moved\n[part](../electronic_connector_jst_ph_test/README.md)')
    assert not working_action._verified_redirect(old)
    (target / 'working.yaml').write_text('name: test')
    assert working_action._verified_redirect(old)
    (old / 'unexpected').touch()
    assert not working_action._verified_redirect(old)


def test_both_runners_report_failures_and_clean_rerun(tmp_path, monkeypatch):
    import action_regenerate_all as exact
    import oomlout_roboclick as robo
    from kicad_agents import run_error_report
    root = tmp_path / 'parts'
    root.mkdir()
    log = tmp_path / 'errors.txt'
    log.write_text('old failure must not determine exit\n')
    monkeypatch.setattr(run_error_report, 'run_error_log_path', lambda: log)
    monkeypatch.setattr(robo, 'build_action_lookup', lambda **kw: {})
    names = ('a_good', 'b_failing_child', 'c_missing', 'd_later', 'e_review', 'electronic_connector_jst_ph_target')
    for name in names:
        part = root / name
        part.mkdir()
        modes = {'oomlout_corel_roboclick_1': {'actions': [{'command': 'fixture', 'file_python': 'child.py'}]},
                 'oomlout_corel_roboclick_2': {'actions': [{'command': 'web'}]}}
        if name == 'c_missing': modes['oomlout_corel_roboclick_1']['file_test'] = 'required.txt'
        (part / 'working.yaml').write_text(yaml.safe_dump(modes, sort_keys=False))
    (root / 'b_failing_child' / 'stale.txt').write_text('old')
    review = root / 'e_review' / 'data/kicad'
    review.mkdir(parents=True)
    (review / 'manifest.json').write_text(json.dumps({'status': 'needs_review', 'issues': ['pinout']}))
    for name, target in [('f_alias', 'electronic_connector_jst_ph_target'), ('g_broken', 'electronic_connector_jst_ph_missing')]:
        folder = root / name
        folder.mkdir()
        (folder / 'README.md').write_text(f'# moved\n[part](../{target}/README.md)')
    state = {'fail': True}
    def run_action(**kw):
        part = Path(kw['directory'])
        action = kw['action']
        if action['command'] == 'fixture':
            if part.name == 'b_failing_child' and state['fail']: return 'exit_no_tab'
            if part.name == 'c_missing' and not state['fail']: (part / 'required.txt').touch()
        if action['command'] == 'web': (part / 'web.yaml').write_text('new')
        return ''
    monkeypatch.setattr(robo, 'run_action', run_action)
    with pytest.raises(RuntimeError): working_action.run_checked_folders(root, mode='all')
    summary = json.loads(log.read_text().split('Run summary: ')[-1])
    assert summary['retry_ids'] == ['b_failing_child', 'c_missing', 'g_broken']
    assert summary['totals']['reviews'] == 1 and summary['verified_aliases'] == ['f_alias']
    assert not (root / 'b_failing_child/web.yaml').exists()
    assert (root / 'd_later/web.yaml').exists()
    monkeypatch.setattr(exact, 'REPOSITORY_ROOT', tmp_path)
    monkeypatch.setattr(exact, 'log_run_error', lambda *a, **k: None)
    with pytest.raises(RuntimeError): exact.run_actions(exact_part_id='b_failing_child')
    assert json.loads(log.read_text().split('Run summary: ')[-1])['retry_ids'] == ['b_failing_child']
    state['fail'] = False
    (root / 'g_broken/README.md').write_text('# moved\n[part](../electronic_connector_jst_ph_target/README.md)')
    result = working_action.run_checked_folders(root, mode='all')
    assert result['retry_ids'] == [] and result['totals']['reviews'] == 1
    exact.run_actions(exact_part_id='b_failing_child')
    assert json.loads(log.read_text().split('Run summary: ')[-1])['retry_ids'] == []
    assert (root / 'b_failing_child/web.yaml').is_file()
