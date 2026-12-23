import copy
import json

import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions


KEY = 'electronic_ic_logic_single_schmitt_trigger_inverter_sot_353_5_toshiba_tc7s14fu_lf'
MASTER = '74xGxx:74LVC1G14'
DATASHEET = 'https://toshiba.semicon-storage.com/info/TC7S14F_datasheet_en_20140301.pdf?did=20193&prodName=TC7S14F'


def test_symbol_only_matches_toshiba_pinout_and_metadata():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert not part['kicad']['allow_project_fallback']
    assert cad.library_current(part, directory)
    library = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    pins = [pin for unit in cad.sx.children(symbol, 'symbol') for pin in cad.sx.children(unit, 'pin')]
    assert {str(cad.sx.value(p, 'number')): (str(p[1]), str(p[2])) for p in pins} == {
        '1': ('no_connect', 'line'), '2': ('input', 'line'),
        '3': ('power_in', 'line'), '4': ('output', 'inverted'),
        '5': ('power_in', 'line'),
    }
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    assert cad.sx.property_value(symbol, 'Datasheet') == DATASHEET
    assert 'Toshiba TC7S14FU' in cad.sx.property_value(symbol, 'Description')


def test_recheck_disables_fallback_and_does_not_publish_symbol(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
