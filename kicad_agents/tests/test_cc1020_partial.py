import copy
import json
import yaml
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions

KEY = 'electronic_ic_rf_sub_ghz_rf_transceiver_qfn_32_ep_texas_instruments_cc1020rssr'
MASTER = '74xx:74HC595'


def test_datasheet_pinout_and_guard(monkeypatch):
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
    expected = ['PCLK', 'PDI', 'PDO', 'DGND', 'DVDD', 'DGND', 'DCLK', 'DIO', 'LOCK', 'XOSC_Q1', 'XOSC_Q2', 'AVDD', 'AVDD', 'LNA_EN', 'PA_EN', 'AVDD', 'R_BIAS', 'AVDD', 'RF_IN', 'AVDD', 'RF_OUT', 'AVDD', 'AVDD', 'VC', 'AGND', 'AD_REF', 'AVDD', 'CHP_OUT', 'AVDD', 'DGND', 'DVDD', '~{PSEL}', 'AGND_PAD']
    assert {n: x[0] for n, x in pins.items()} == dict(zip(map(str, range(1, 34)), expected))
    assert pins['7'][1] == pins['9'][1] == 'tri_state'
    assert pins['8'][1] == 'bidirectional' and pins['33'][1] == 'power_in'
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    assert cad.sx.property_value(symbol, 'Value') == 'CC1020RSSR'
    row = copy.deepcopy(decisions()[KEY]); row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert part['kicad']['allow_project_fallback'] is False
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
