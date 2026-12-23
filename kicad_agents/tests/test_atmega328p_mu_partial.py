import copy
import json
import shutil
import subprocess
import uuid

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions

KEY = 'electronic_ic_microcontroller_8_bit_avr_qfn_32_5_mm_x_5_mm_microchip_atmega328p_mu'
MASTER = 'MCU_Microchip_ATmega:ATmega328P-M'


def generated():
    directory = cad.ROOT / 'parts' / KEY
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    library = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    return directory, manifest, part, cad.sx.children(library, 'symbol')[0]


def test_datasheet_pinout_and_symbol_only_guard(monkeypatch):
    directory, manifest, part, symbol = generated()
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    pins = {cad.sx.value(p, 'number'): cad.sx.value(p, 'name') for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    expected = ['PD3', 'PD4', 'GND', 'VCC', 'GND', 'VCC', 'XTAL1/PB6', 'XTAL2/PB7', 'PD5', 'PD6', 'PD7', 'PB0', 'PB1', 'PB2', 'PB3', 'PB4', 'PB5', 'AVCC', 'ADC6', 'AREF', 'GND', 'ADC7', 'PC0', 'PC1', 'PC2', 'PC3', 'PC4', 'PC5', '~{RESET}/PC6', 'PD0', 'PD1', 'PD2', 'GND']
    assert pins == dict(zip(map(str, range(1, 34)), expected))
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    assert cad.sx.property_value(symbol, 'Value') == 'ATmega328P-MU'
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert part['kicad']['allow_project_fallback'] is False
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']


def test_stacked_supplies_export_as_connected_nets(tmp_path):
    cli = shutil.which('kicad-cli')
    if not cli:
        pytest.skip('KiCad CLI unavailable')
    _, _, _, symbol = generated()
    symbol[1] = cad.sx.q('Test:ATmega328P')
    for unit in cad.sx.children(symbol, 'symbol'):
        unit[1] = cad.sx.q(str(unit[1]).replace(KEY + '_', 'ATmega328P_'))
    root = str(uuid.uuid4())
    labels = ' '.join(f'(label "{name}" (at {x} {y} 0) (effects (font (size 1.27 1.27))) (uuid "{uuid.uuid4()}"))'
                      for name, x, y in [('GNDTEST', 100, 138.1), ('VCCTEST', 100, 61.9), ('AVCCTEST', 102.54, 61.9)])
    schematic = f'''(kicad_sch (version 20250114) (generator "test") (uuid "{root}") (paper "A4")
      (lib_symbols {cad.sx.dumps(symbol)}) {labels}
      (symbol (lib_id "Test:ATmega328P") (at 100 100 0) (unit 1) (in_bom yes) (on_board yes) (dnp no)
        (uuid "{uuid.uuid4()}") (property "Reference" "U1" (at 105 100 0) (effects (font (size 1.27 1.27))))
        (property "Value" "ATmega328P" (at 105 102 0) (effects (font (size 1.27 1.27))))
        (instances (project "stacked" (path "/{root}" (reference "U1") (unit 1))))) (embedded_fonts no))'''
    source, output = tmp_path / 'stacked.kicad_sch', tmp_path / 'stacked.net'
    source.write_text(schematic, encoding='utf8')
    subprocess.run([cli, 'sch', 'export', 'netlist', '--output', str(output), str(source)], check=True, capture_output=True)
    netlist = cad.sx.parse(output.read_text(encoding='utf8'))
    nets = cad.sx.child(netlist, 'nets')
    result = {cad.sx.value(n, 'name'): {cad.sx.value(node, 'pin') for node in cad.sx.children(n, 'node')}
              for n in cad.sx.children(nets, 'net') if cad.sx.value(n, 'name') in {'/GNDTEST', '/VCCTEST', '/AVCCTEST'}}
    assert result == {'/GNDTEST': {'3', '5', '21', '33'}, '/VCCTEST': {'4', '6'}, '/AVCCTEST': {'18'}}
