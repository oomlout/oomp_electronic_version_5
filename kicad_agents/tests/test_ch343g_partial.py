import copy
import json
import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions

KEY = 'electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch343g'
MASTER = 'Interface_USB:CH343G'


def test_pin_functions_and_partial_guard(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    library = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol = cad.sx.children(library, 'symbol')[0]
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1]) for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    names = ['GND', 'TXD', 'RXD', 'V3', 'UD+', 'UD-', 'VBUS', '~{ACT}', '~{DCD}', '~{DTR}/TNOW', '~{RTS}', '~{DSR}', '~{CTS}', '~{RI}', 'VIO', 'VDD5']
    assert {n: x[0] for n, x in pins.items()} == dict(zip(map(str, range(1, 17)), names))
    assert pins['4'][1] == 'passive' and pins['10'][1] == 'bidirectional'
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    assert cad.sx.property_value(symbol, 'Value') == 'CH343G'
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert part['kicad']['allow_project_fallback'] is False
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
