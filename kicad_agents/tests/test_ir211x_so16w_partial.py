import copy
import json

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_unmatched_extra import main as unmatched_extras


CASES = [('ir2110strpbf', 'IR2110S'), ('ir2112spbf', 'IR2112S'), ('ir2113strpbf', 'IR2113S')]
NAMES = ['LO', 'COM', 'VCC', 'NC', 'NC', 'VS', 'VB', 'HO', 'NC', 'NC',
         'VDD', 'HIN', 'SD', 'LIN', 'VSS', 'NC']
TYPES = ['output', 'power_in', 'power_in', 'no_connect', 'no_connect', 'passive',
         'passive', 'output', 'no_connect', 'no_connect', 'power_in', 'input', 'input',
         'input', 'power_in', 'no_connect']


@pytest.mark.parametrize('suffix,master', CASES)
def test_ir211x_symbol_only_and_numbered_pins(suffix, master):
    key = 'electronic_ic_driver_half_bridge_gate_driver_soic_16_infineon_' + suffix
    directory = cad.ROOT / 'parts' / key
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', 'Driver_FET:' + master)]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    sym = cad.Masters().symbol('Driver_FET:' + master)
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip(map(str, range(1, 17)), zip(NAMES, TYPES)))
    generated = {}
    unmatched_extras(extras_dict={key: generated})
    assert [generated['pins'][f'pin_{n}']['name'] for n in range(1, 17)] == NAMES
    assert generated['dimensions_mm'] == {'length': 10.3, 'width': 7.5}


@pytest.mark.parametrize('suffix,master', CASES)
def test_ir211x_guard_returns_without_partial_approval(monkeypatch, suffix, master):
    key = 'electronic_ic_driver_half_bridge_gate_driver_soic_16_infineon_' + suffix
    directory = cad.ROOT / 'parts' / key
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[key])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), key, row)
    add_kicad_details(part)
    assert 'lead position' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
