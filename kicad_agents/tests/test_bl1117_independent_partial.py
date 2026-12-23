import copy
import io
import json

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions, partial_matches


KEY = 'electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_shanghai_belling_bl1117_33cx'


def test_bl1117_independent_assets_keep_compatibility_blocker():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert {a['kind'] for a in manifest['assets']} == {'symbol', 'machine_solder', 'hand_solder'}
    assert 'combined CAD set is not approved' in manifest['issues'][0]
    assert 'tab-to-output' in manifest['issues'][0]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    symbol_asset = next(a for a in manifest['assets'] if a['kind'] == 'symbol')
    root = cad.sx.parse((directory / 'data/kicad' / symbol_asset['file']).read_text(encoding='utf8'))
    symbol = cad.sx.child(root, 'symbol')
    properties = {str(p[1]): str(p[2]) for p in cad.sx.children(symbol, 'property')}
    assert properties['Footprint'] == ''
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    assert pins == {'1': ('GND', 'power_in'), '2': ('VO', 'power_out'), '3': ('VI', 'power_in')}
    changed = copy.deepcopy(manifest['assets'])
    changed[0]['sha256'] = '0' * 64
    assert not partial_matches(decisions()[KEY], changed)


def test_bl1117_guard_returns_when_decision_reverts(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', machine_solder='', hand_solder='', asset_digest='', reason='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert 'tab-net' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']


def test_changed_compatibility_blocker_requires_rebuild(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row['reason'] = 'A different unresolved compatibility blocker.'
    monkeypatch.setitem(decisions(), KEY, row)
    assert not cad.library_current(part, directory)


def test_independent_assets_require_compatibility_blocker(monkeypatch):
    from pathlib import Path

    original_open = Path.open
    registry = Path('config/kicad_review_decisions.csv').resolve()

    def open_registry_without_reason(path, *args, **kwargs):
        stream = original_open(path, *args, **kwargs)
        if path.resolve() != registry:
            return stream
        contents = stream.read()
        stream.close()
        contents = contents.replace(
            'Confirm manufacturer tab-to-output connectivity and correct the maximum-body courtyard before approving combined use.', '')
        return io.StringIO(contents)

    decisions.cache_clear()
    try:
        monkeypatch.setattr(Path, 'open', open_registry_without_reason)
        with pytest.raises(ValueError, match='require a compatibility blocker'):
            decisions()
    finally:
        decisions.cache_clear()
