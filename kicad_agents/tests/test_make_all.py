"""Exercise the full build without running any real part actions."""
import json
import sys
from types import SimpleNamespace

import pytest

import action_generate_navigation as navigation
import action_make_all
from helper._framework import documentation
from kicad_agents import kicad_library_agent as library, run_error_report as report
import working
import working_action


@pytest.fixture
def build_root(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(action_make_all, 'ROOT', tmp_path)
    monkeypatch.setattr(navigation, 'REPOSITORY_ROOT', tmp_path)
    monkeypatch.setattr(navigation, 'NAVIGATION_ROOT', tmp_path / 'navigation')
    monkeypatch.setattr(report, 'REPOSITORY_ROOT', tmp_path)
    monkeypatch.setattr(working, 'RUN_ERROR_LOG', report.run_error_log_path())
    monkeypatch.setenv('_OOMP_MAKE_ALL_LOG_PATH', str(tmp_path / 'run.log'))
    return tmp_path


def test_full_build_packages_existing_assets_and_indexes(build_root, monkeypatch):
    root = build_root
    (root / 'helper').mkdir()
    (root / 'helper/project.yaml').write_text('name: Test\n')
    for name in ('working_oomp_populate', 'working_oomp', 'working_scad', 'working_svg', 'working_delete'):
        monkeypatch.setitem(sys.modules, name, SimpleNamespace(main=lambda **kw: None))
    monkeypatch.setattr(library, 'build_part', lambda *a, **kw: pytest.fail('duplicate part build'))
    part_id = 'electronic_resistor_example'

    def actions(directory, **kwargs):
        part = root / directory / part_id
        cad = part / 'data/kicad'
        cad.mkdir(parents=True)
        (part / 'working.yaml').write_text(
            f'id: {part_id}\ntaxonomy_1: electronic\ntaxonomy_2: resistor\ntaxonomy_3: example\n')
        (cad / 'example.kicad_sym').write_text('(kicad_symbol_lib (symbol "Test"))')
        (cad / 'example.kicad_mod').write_text('(footprint "Example")')
        (cad / 'manifest.json').write_text(json.dumps({
            'oomp_id': part_id, 'status': 'needs_review', 'issues': ['check pad'],
            'assets': [{'kind': 'symbol', 'file': 'example.kicad_sym'},
                       {'kind': 'machine_solder', 'file': 'example.kicad_mod'}],
        }))
        return report.append_run_summary('working_action', [part_id], [], reviews=[{'id': part_id}])

    monkeypatch.setattr(working_action, 'run_checked_folders', actions)
    result = action_make_all.main()
    assert json.loads((root / 'run.summary.json').read_text()) == result
    assert result['reviews'] == [{'id': part_id}]
    assert result['build']['status'] == 'complete'
    assert result['drawing_coverage']['parts'] == 1
    assert result['drawing_coverage']['missing']['dimensions'] == 1
    assert part_id in (root / 'report/drawing_coverage.csv').read_text(encoding='utf-8-sig')
    stages = result['build']['completed']
    assert list(stages) == ['components', 'kicad_package', 'navigation', 'helper_documentation']
    assert stages['kicad_package'] == {'parts': 1, 'assets': 2, 'needs_review': 1}
    assert stages['helper_documentation']['files_changed'] > 0
    libraries = root / 'kicad_libraries'
    assert 'Test' in (libraries / 'OOMP.kicad_sym').read_text()
    assert (libraries / f'OOMP_MachineSolder.pretty/{part_id}.kicad_mod').is_file()
    assert part_id in (libraries / 'NEEDS_REVIEW.md').read_text()
    assert (root / 'navigation/electronic/resistor/README.md').is_file()
    for ext in ('html', 'md', 'json'):
        assert (root / f'helper/documentation.{ext}').is_file()


@pytest.mark.parametrize('stage', ['kicad_package', 'navigation', 'helper_documentation'])
def test_shared_failure_stops_and_preserves_part_report(build_root, monkeypatch, stage):
    calls = []

    def run(name, result):
        def step(*args, **kwargs):
            calls.append(name)
            if name == stage:
                raise RuntimeError('fixture failure')
            return result
        return step

    monkeypatch.setattr(working, 'run', lambda **kw: report.append_run_summary('working_action', ['ok'], []))
    monkeypatch.setattr(library, 'package_libraries', run('kicad_package', dict(parts=1, assets=1, needs_review=0)))
    monkeypatch.setattr(navigation, 'generate', run('navigation', None))
    monkeypatch.setattr(documentation, 'generate_documentation', run('helper_documentation', []))
    with pytest.raises(RuntimeError, match='fixture failure'):
        action_make_all.main()
    order = ['kicad_package', 'navigation', 'helper_documentation']
    assert calls == order[:order.index(stage) + 1]
    summary = json.loads((build_root / 'run.summary.json').read_text())
    assert summary['totals']['completed'] == 1
    assert summary['build']['status'] == 'failed'
    assert summary['build']['failed_stage'] == stage
    assert list(summary['build']['completed']) == ['components', *calls[:-1]]
    assert f'action_make_all.{stage}' in report.run_error_log_path().read_text()
