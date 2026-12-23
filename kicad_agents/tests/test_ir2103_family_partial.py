import copy
import json
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions

PREFIX = 'electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_'

@pytest.mark.parametrize('suffix,master,names', [
    ('ir2101strpbf', 'Driver_FET:IR2101', ['VCC', 'HIN', 'LIN', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2103strpbf', 'Driver_FET:IR2103', ['VCC', 'HIN', '~{LIN}', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2104strpbf', 'Driver_FET:IR2104', ['VCC', 'IN', '~{SD}', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2108strpbf', 'Driver_FET:IR2108', ['VCC', 'HIN', '~{LIN}', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2109strpbf', 'Driver_FET:IR2109', ['VCC', 'IN', '~{SD}', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2184strpbf', 'Driver_FET:IR2184', ['IN', '~{SD}', 'COM', 'LO', 'VCC', 'VS', 'HO', 'VB']),
])
def test_symbol_only_and_guard(monkeypatch, suffix, master, names):
    key = PREFIX + suffix
    directory = cad.ROOT / 'parts' / key
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    complete = suffix in {'ir2101strpbf', 'ir2103strpbf', 'ir2104strpbf', 'ir2108strpbf', 'ir2109strpbf', 'ir2184strpbf'}
    assert manifest['status'] == ('complete' if complete else 'partial_approved')
    expected = {('symbol', master)}
    if complete:
        expected.add(('machine_solder', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'))
    assert {(a['kind'], a['source']) for a in manifest['assets']} == expected
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    library = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol = cad.sx.children(library, 'symbol')[0]
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1]) for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    pin_types = {'VCC': 'power_in', 'COM': 'power_in', 'HIN': 'input', 'LIN': 'input', '~{LIN}': 'input', 'IN': 'input', '~{SD}': 'input', 'LO': 'output', 'HO': 'output', 'VS': 'passive', 'VB': 'passive', 'NC': 'no_connect'}
    assert pins == {str(i): (name, pin_types[name]) for i, name in enumerate(names, 1)}
    assert cad.sx.property_value(symbol, 'Footprint') == ('OOMP_MachineSolder:' + key if complete else '')
    assert cad.sx.property_value(symbol, 'Value') == suffix.upper()
    row = dict(id=key, decision='recheck', symbol='', machine_solder='', hand_solder='', asset_digest='', reason='')
    monkeypatch.setitem(decisions(), key, row)
    add_kicad_details(part)
    assert part['kicad']['allow_project_fallback'] is False
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
