import copy
import json
import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_unmatched_extra import main as unmatched_extras

KEY = 'electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_89_3_utc_unisonic_tech_78l05g_ab3_r'
MASTER = 'Regulator_Linear:L78L05_SOT89'


def test_generated_symbol_and_population():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    lib = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(lib, 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1])) for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    assert pins == {'1': ('OUT', 'power_out'), '2': ('GND', 'power_in'), '3': ('IN', 'power_in')}
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    extra = {}
    unmatched_extras(extras_dict={KEY: extra})
    assert [extra['pins'][f'pin_{n}']['name'] for n in range(1, 4)] == ['OUT', 'GND', 'IN']


def test_recheck_blocks_all_assets(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
