import copy
import json
import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_unmatched_extra import main as unmatched_extras

KEY = ('electronic_crystal_sip_3_2_5mm_through_hole_ceramic_resonator_4_mhz_15_pf_30_ohm_esr_'
       'murata_electronics_cstls4m00g53_b0')


def test_resonator_symbol_and_durable_part_data():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', 'Device:Resonator')]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    symbol = cad.Masters().symbol('Device:Resonator')
    pins = {cad.sx.value(p, 'number'): p[1] for unit in cad.sx.children(symbol, 'symbol')
            for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': 'passive', '2': 'passive', '3': 'passive'}
    generated = {}
    unmatched_extras(extras_dict={KEY: generated})
    assert [generated['pins'][f'pin_{n}']['name'] for n in range(1, 4)] == ['RESONATOR', 'COMMON', 'RESONATOR']
    assert generated['dimensions_mm'] == {'length': 8.0, 'width': 3.0}


def test_resonator_recheck_never_uses_fallback(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
