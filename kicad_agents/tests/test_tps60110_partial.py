import copy
import json

import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions


KEY = 'electronic_ic_power_management_charge_pump_regulated_converter_htssop_20_ep_texas_instruments_tps60110pwpr'
MASTER = '74xx:74HC595'
PINS = [('GND', 'power_in'), ('SYNC', 'input'), ('ENABLE', 'input'), ('FB', 'input'),
        ('OUT', 'power_out'), ('C1+', 'passive'), ('IN', 'power_in'), ('C1-', 'passive'),
        ('PGND', 'power_in'), ('PGND', 'power_in'), ('PGND', 'power_in'), ('PGND', 'power_in'),
        ('C2-', 'passive'), ('IN', 'power_in'), ('C2+', 'passive'), ('OUT', 'passive'),
        ('SKIP', 'input'), ('COM', 'input'), ('CLK', 'input'), ('GND', 'power_in'),
        ('PowerPAD', 'passive')]


def test_ti_numbered_pins_and_powerpad_are_visible_and_unbound():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert not part['kicad']['allow_project_fallback'] and cad.library_current(part, directory)
    library = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    pins = [p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')]
    assert len(pins) == 21
    assert {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1])) for p in pins} == dict(zip(map(str, range(1, 22)), PINS))
    assert all(cad.sx.child(p, 'hide') is None for p in pins)
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    assert cad.sx.property_value(symbol, 'Datasheet') == 'https://www.ti.com/lit/ds/symlink/tps60110.pdf'


def test_recheck_restores_guard(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert part['kicad_review_blocked'] and not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
