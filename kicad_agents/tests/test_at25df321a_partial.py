import copy
import json
import pytest
import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_unmatched_extra import main as unmatched_extras

KEY = 'electronic_ic_memory_spi_nor_flash_32_mbit_soic_8_208mil_renesas_at25df321a_sh_t'
MASTER = 'Memory_Flash:AT25SF081-SSHD-X'
EXPECTED = {'1': ('~{CS}', 'input'), '2': ('SO/SOI', 'bidirectional'),
            '3': ('~{WP}', 'input'), '4': ('GND', 'power_in'),
            '5': ('SI/SIO', 'bidirectional'), '6': ('SCK', 'input'),
            '7': ('~{HOLD}', 'input'), '8': ('VCC', 'power_in')}


def pins(symbol):
    return {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}


def test_generated_symbol_and_durable_population():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    lib = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(lib, 'symbol')
    assert pins(symbol) == EXPECTED
    assert next(p[2] for p in cad.sx.children(symbol, 'property') if p[1] == 'Footprint') == ''
    generated = {}
    unmatched_extras(extras_dict={KEY: generated})
    assert [generated['pins'][f'pin_{n}']['name'] for n in range(1, 9)] == ['CS', 'SO/SOI', 'WP', 'GND', 'SI/SIO', 'SCK', 'HOLD', 'VCC']
    assert generated['dimensions_mm'] == {'length': 5.24, 'width': 5.29}


def test_symbol_transform_rejects_changed_master():
    symbol = cad.Masters().symbol(MASTER)
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin') if cad.sx.value(p, 'number') == '3')
    pin[1] = cad.sx.Atom('input')
    with pytest.raises(ValueError, match='reviewed AT25SF081'):
        cad.atmel_at25df321a_symbol(symbol)


def test_recheck_holds_symbol_and_disables_fallback(monkeypatch):
    part = yaml.safe_load((cad.ROOT / 'parts' / KEY / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
