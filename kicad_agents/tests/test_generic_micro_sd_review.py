import csv
import json
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_decisions import decisions

KEYS = ['electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit',
        'electronic_connector_micro_sd_push_push_micro_sd_external_pin']

@pytest.mark.parametrize('key', KEYS)
def test_unknown_socket_cannot_export_unverified_cad(key):
    directory = cad.ROOT / 'parts' / key
    part = yaml.safe_load((directory/'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory/'data/kicad/manifest.json').read_text(encoding='utf8'))
    with (cad.ROOT/'queue/terra_cad_review.csv').open(encoding='utf-8-sig',newline='') as f:
        row, = [r for r in csv.DictReader(f) if r['id'] == key]
    assert row['status'] == 'blocked' and 'order code' in row['result_evidence']
    assert decisions()[key]['decision'] == 'recheck'
    assert part['kicad']['allow_project_fallback'] is False
    assert manifest['status'] == 'needs_review' and manifest['assets'] == []
    selected, _ = cad.select_sources(part,cad.Masters(),{})
    assert not any(selected.get(kind) for kind in ('symbol','machine_solder','hand_solder'))
