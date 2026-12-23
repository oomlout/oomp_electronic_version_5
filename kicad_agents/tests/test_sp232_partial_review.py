import copy
import json
from pathlib import Path

import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions


KEY = 'electronic_ic_interface_rs_232_transceiver_soic_16_maxlinear_sp232een_l_tr'


def test_sp232_symbol_only_approval_and_pin_types():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(asset['kind'], asset['source']) for asset in manifest['assets']] == [
        ('symbol', 'Interface_UART:MAX232')]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    symbol = cad.Masters().symbol('Interface_UART:MAX232')
    pins = {cad.sx.value(pin, 'number'): (cad.sx.value(pin, 'name'), pin[1])
            for unit in cad.sx.children(symbol, 'symbol') for pin in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip(map(str, range(1, 17)), [
        ('C1+', 'passive'), ('VS+', 'power_out'), ('C1-', 'passive'),
        ('C2+', 'passive'), ('C2-', 'passive'), ('VS-', 'power_out'),
        ('T2OUT', 'output'), ('R2IN', 'input'), ('R2OUT', 'output'),
        ('T2IN', 'input'), ('T1IN', 'input'), ('R1OUT', 'output'),
        ('R1IN', 'input'), ('T1OUT', 'output'), ('GND', 'power_in'),
        ('VCC', 'power_in')]))


def test_sp232_guard_returns_if_partial_decision_changes(monkeypatch):
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert part.get('kicad_review_blocked')
    assert cad.select_sources(part, cad.Masters(), {})[0]['symbol'] == ''


def test_sp3485_symbol_only_approval_and_pin_types():
    key = 'electronic_ic_interface_rs_485_transceiver_soic_8_maxlinear_sp3485en_l_tr'
    directory = cad.ROOT / 'parts' / key
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(asset['kind'], asset['source']) for asset in manifest['assets']] == [
        ('symbol', 'Interface_UART:SP3485EN')]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    symbol = cad.Masters().symbol('Interface_UART:SP3485EN')
    pins = {cad.sx.value(pin, 'number'): (cad.sx.value(pin, 'name'), pin[1])
            for unit in cad.sx.children(symbol, 'symbol') for pin in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip(map(str, range(1, 9)), [
        ('RO', 'output'), ('~{RE}', 'input'), ('DE', 'input'), ('DI', 'input'),
        ('GND', 'power_in'), ('A', 'bidirectional'), ('B', 'bidirectional'),
        ('VCC', 'power_in')]))
