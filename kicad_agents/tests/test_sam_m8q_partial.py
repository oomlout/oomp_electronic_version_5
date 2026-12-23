import copy
import json

import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions


KEY = 'electronic_sensor_gnss_module_u_blox_sam_m8q'
MASTER = 'RF_GPS:SAM-M8Q'
PINS = {
    '1': 'GND', '2': 'VCC_IO', '3': 'V_BCKP', '4': 'GND', '5': 'GND',
    '6': 'GND', '7': 'TIMEPULSE', '8': '~{SAFEBOOT}', '9': 'SDA', '10': 'GND',
    '11': 'GND', '12': 'SCL', '13': 'TXD', '14': 'RXD', '15': 'GND',
    '16': 'GND', '17': 'VCC', '18': '~{RESET}', '19': 'EXTINT', '20': 'GND',
}


def test_symbol_matches_manufacturer_pinout_and_is_unbound():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert not part['kicad']['allow_project_fallback'] and cad.library_current(part, directory)
    library = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    pins = [p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')]
    assert {cad.sx.value(p, 'number'): cad.sx.value(p, 'name') for p in pins} == PINS
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    assert cad.sx.property_value(symbol, 'Value') == 'SAM-M8Q'
    fields = {str(p[1]): cad.sx.child(p, 'at') for p in cad.sx.children(symbol, 'property')}
    assert tuple(map(float, fields['Reference'][1:3])) == (0, 19.05)
    assert tuple(map(float, fields['Value'][1:3])) == (0, 16.51)


def test_recheck_restores_guard_and_disables_fallback(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert part['kicad_review_blocked'] and not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
