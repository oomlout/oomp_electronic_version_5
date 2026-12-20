"""Requests from a different checkout must never start a build or lose evidence."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def submit(tmp_path):
    tool = tmp_path / 'electronics/tools/request_part.py'
    tool.parent.mkdir(parents=True)
    shutil.copy2(ROOT / 'tools/request_part.py', tool)
    caller = tmp_path / 'other'
    caller.mkdir()

    def run(*args, repo='controller', kind='exact', requirements='3.3 V ±5%'):
        return subprocess.run([
            sys.executable, '-X', 'utf8', str(tool), '--kind', kind, '--repo', repo,
            '--source', 'board/bom.csv U1', '--description', 'Regulator',
            '--package', 'SOT-23-5', '--requirements', requirements, *args,
        ], cwd=caller, capture_output=True, encoding='utf-8')
    return run


def test_submit_once_across_repositories(tmp_path, submit):
    inbox = tmp_path / 'electronics/queue/requests'
    identity = ['--manufacturer', 'Example', '--mpn', 'ABC/OT']
    check = submit('--check', *identity)
    assert check.returncode == 0 and 'Preview only' in check.stdout
    assert not inbox.exists()
    first = submit(*identity, '--product-url', 'https://example.org/part?variant=3')
    assert first.returncode == 0 and 'Queued:' in first.stdout
    path, = inbox.glob('*.json')
    data = json.loads(path.read_text(encoding='utf-8'))
    assert data['id'] == path.stem and data['status'] == 'queued'
    assert data['mpn'] == 'ABC/OT' and data['requirements'] == '3.3 V ±5%'
    assert data['repo'] == 'controller' and data['source'] == 'board/bom.csv U1'
    data.update(status='matched', resolution='existing part')
    path.write_text(json.dumps(data), encoding='utf-8')
    for flags in [[], ['--check']]:
        repeat = submit(*flags, '--manufacturer', 'example', '--mpn', 'abc/ot', repo='second')
        assert repeat.returncode == 0 and 'Existing request (matched)' in repeat.stdout
        assert list(inbox.glob('*.json')) == [path]
        assert json.loads(path.read_text(encoding='utf-8')) == data
    assert submit('--manufacturer', 'Example', '--mpn', 'ABC-OT').returncode == 0
    assert len(list(inbox.glob('*.json'))) == 2
    assert not list((tmp_path / 'other').iterdir())
    assert not (tmp_path / 'electronics/parts').exists()


def test_alternate_identifiers_and_generic_variants(tmp_path, submit):
    assert submit('--supplier', 'Example', '--sku', '000123').returncode == 0
    assert submit('--product-url', 'https://example.org/product/23').returncode == 0
    assert submit(kind='generic').returncode == 0
    assert submit(kind='generic', requirements='1.8 V').returncode == 0
    assert len(list((tmp_path / 'electronics/queue/requests').glob('*.json'))) == 4


def test_generic_units_preserve_case():
    from tools.request_part import request_id
    part = dict(kind='generic', description='Resistor', package='0805')
    assert request_id(dict(part, requirements='1 mOhm')) != request_id(dict(part, requirements='1 MOhm'))


@pytest.mark.parametrize('args', [[], ['--mpn', 'ABC'], ['--product-url', 'file:///private'],
                                  ['--product-url', 'https://token@example.org/part']])
def test_unidentified_or_invalid_request_writes_nothing(tmp_path, submit, args):
    assert submit(*args).returncode != 0
    assert not (tmp_path / 'electronics/queue').exists()


def test_request_assignment_is_opt_in():
    def prompt(*args):
        return subprocess.run([sys.executable, str(ROOT / 'kicad_agents/astra_part_intake.py'),
                               '--show-prompt', *args], capture_output=True, text=True)
    result = prompt('--requests', '--count', '3')
    assert result.returncode == 0
    assert 'REQUEST_PART.md' in result.stdout and '3 queued requests' in result.stdout
    assert 'recommended_parts_ranked.md' not in result.stdout
    assert 'recommended_parts_ranked.md' in prompt().stdout
    assert prompt('--requests', '--start-rank', '5').returncode != 0
