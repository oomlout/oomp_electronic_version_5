import copy
import json

import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions


KEY = 'electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12'
MASTER = 'Connector:USB_C_Receptacle_USB2.0_16P'
PINS = {
    'A1': 'GND', 'A4': 'VBUS', 'A5': 'CC1', 'A6': 'D+', 'A7': 'D-',
    'A8': 'SBU1', 'A9': 'VBUS', 'A12': 'GND', 'B1': 'GND', 'B4': 'VBUS',
    'B5': 'CC2', 'B6': 'D+', 'B7': 'D-', 'B8': 'SBU2', 'B9': 'VBUS',
    'B12': 'GND', 'SH': 'SHIELD',
}


def test_hro_contact_functions_and_independent_symbol():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert not part['kicad']['allow_project_fallback'] and cad.library_current(part, directory)
    library = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    pins = [p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')]
    assert {str(cad.sx.value(p, 'number')): str(cad.sx.value(p, 'name')) for p in pins} == PINS
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    assert 'TYPE-C-31-M-12' in cad.sx.property_value(symbol, 'Description')


def test_recheck_retains_guard_and_no_fallback(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert part['kicad_review_blocked'] and not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
