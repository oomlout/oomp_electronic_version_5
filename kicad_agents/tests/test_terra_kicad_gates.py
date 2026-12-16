import hashlib
import json
from pathlib import Path

import yaml

from kicad_agents import kicad_library_agent as lib
from kicad_agents import kicad_render_action as render


def test_library_gate_rechecks_selection_and_promised_files(tmp_path):
    folder = tmp_path / 'electronic_test_resistor'
    folder.mkdir()
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'resistor', 'md5_6_alpha': 'ABC123',
            'kicad': {'symbol': 'Device:R', 'machine_solder': 'Resistor_SMD:R_0603_1608Metric',
                      'allow_project_fallback': False}}
    (folder / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    out = folder / 'data/kicad'
    out.mkdir(parents=True)
    stale = {'oomp_id': folder.name, 'status': 'needs_review', 'assets': [], 'issues': ['old']}
    (out / 'manifest.json').write_text(json.dumps(stale))
    (out / 'manifest.yaml').write_text(yaml.safe_dump(stale))
    masters = lib.Masters()
    assert not lib.library_current(part, folder, masters, {})
    result = lib.build_part(folder, masters, {})
    assert result['status'] == 'complete'
    assert lib.library_current(part, folder, masters, {})
    assert lib.library_current(part, folder, masters, {})
    changed = dict(part, kicad=dict(part['kicad'], symbol='Device:R_Small'))
    assert not lib.library_current(changed, folder, masters, {})
    (out / result['assets'][0]['file']).unlink()
    assert not lib.library_current(part, folder, masters, {})


def test_render_zero_asset_review_and_verified_cache(tmp_path, monkeypatch):
    folder = tmp_path / 'electronic_test'
    out = folder / 'data/kicad'
    out.mkdir(parents=True)
    manifest = {'oomp_id': folder.name, 'status': 'needs_review', 'assets': [], 'issues': ['no verified master']}
    path = out / 'manifest.json'
    path.write_text(json.dumps(manifest))
    (out / 'contact_sheet.png').write_bytes(b'old sheet')
    render.build({'directory': str(folder)})
    assert not (out / 'contact_sheet.png').exists()
    assert list((out / 'previous_generated').rglob('contact_sheet.png'))
    asset = out / 'symbol.kicad_sym'
    asset.write_bytes(b'asset')
    manifest.update(status='needs_review', assets=[{'kind': 'symbol', 'file': asset.name,
                    'sha256': hashlib.sha256(asset.read_bytes()).hexdigest()}])
    path.write_text(json.dumps(manifest))
    sheet = out / 'contact_sheet.png'
    sheet.write_bytes(b'good sheet')
    source_hash = hashlib.sha256(path.read_bytes() + Path(render.__file__).read_bytes()).hexdigest()
    (out / 'render_inputs.json').write_text(json.dumps({'source_sha256': source_hash, 'outputs': {
        sheet.name: hashlib.sha256(sheet.read_bytes()).hexdigest()}}))
    monkeypatch.setattr(render, 'find_kicad_cli', lambda: (_ for _ in ()).throw(AssertionError('cache missed')))
    render.build({'directory': str(folder)})
    asset.unlink()
    try:
        render.build({'directory': str(folder)})
        assert False, 'missing promised asset must fail'
    except FileNotFoundError:
        pass
