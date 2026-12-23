import copy
import json
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions

KEY = 'electronic_sensor_air_quality_lga_20_ams_ccs811b_jopr'
MASTER = 'Sensor_Gas:CCS811'
EXPECTED = {'1': ('ADDR', 'input'), '2': ('~{RESET}', 'input'),
            '3': ('~{INT}', 'output'), '4': ('PWM', 'output'),
            '5': ('Sense', 'bidirectional'), '6': ('VDD', 'power_in'),
            '7': ('~{WAKE}', 'input'), '8': ('AUX', 'input'),
            '9': ('SDA', 'bidirectional'), '10': ('SCL', 'input'),
            '11': ('GND', 'power_in')}


def test_approved_symbol_has_manufacturer_pin_map_and_no_footprint():
    d = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((d / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((d / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, d)
    lib = cad.sx.parse((d / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(lib, 'symbol')
    pins = [p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')]
    assert {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1])) for p in pins} == EXPECTED
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    assert cad.sx.property_value(symbol, 'Value') == 'CCS811B-JOPR'


def test_changed_master_pin_is_rejected():
    symbol = cad.Masters().symbol(MASTER)
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin'))
    pin[1] = cad.sx.Atom('passive')
    with pytest.raises(ValueError, match='reviewed sensor master pinout'):
        cad.ams_ccs811_symbol(symbol)


def test_recheck_blocks_cad_and_fallback(monkeypatch):
    d = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((d / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY]); row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
