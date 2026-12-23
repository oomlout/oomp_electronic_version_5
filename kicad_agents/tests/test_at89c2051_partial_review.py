import json

import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_unmatched_extra import main as unmatched_extras


KEY = 'electronic_ic_microcontroller_8_bit_8051_dip_20_microchip_at89c2051_24pu'
SYMBOL = 'MCU_Microchip_8051:AT89C2051-24P'


def test_at89c2051_symbol_approval_and_numbered_pins():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete'
    assert {a['kind']: a['source'] for a in manifest['assets']} == {
        'symbol': SYMBOL, 'machine_solder': 'Package_DIP:DIP-20_W7.62mm',
        'hand_solder': 'Package_DIP:DIP-20_W7.62mm'}
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    symbol = cad.Masters().symbol(SYMBOL)
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    expected = [('RST/VPP', 'input'), ('P3.0', 'bidirectional'), ('P3.1', 'bidirectional'),
                ('XTAL2', 'output'), ('XTAL1', 'input')]
    expected += [(f'P3.{n}', 'bidirectional') for n in range(2, 6)]
    expected += [('GND', 'power_in'), ('P3.7', 'bidirectional')]
    expected += [(f'P1.{n}', 'bidirectional') for n in range(8)]
    expected += [('VCC', 'power_in')]
    assert pins == dict(zip(map(str, range(1, 21)), expected))
    generated = {}
    unmatched_extras(extras_dict={KEY: generated})
    assert [generated['pins'][f'pin_{n}']['name'] for n in range(1, 21)] == [p[0] for p in expected]


def test_at89c2051_guard_returns_if_approval_is_removed(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    part.pop('kicad_at89c2051_dip_review_verified')
    row = dict(id=KEY, machine_solder='', hand_solder='', reason='')
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert 'formed-lead' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
