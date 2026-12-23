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
from working_oomp_populate_unmatched_extra import main as unmatched_extras

KEY = 'electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_30_volt_9_amp_apec_advanced_power_elec_ap4435gm'
MASTER = 'Transistor_FET:FDS9435A'


def generated():
    directory = cad.ROOT / 'parts' / KEY
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    library = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    return directory, manifest, part, cad.sx.children(library, 'symbol')[0]


def test_partial_symbol_and_population():
    directory, manifest, part, symbol = generated()
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    pins = {cad.sx.value(p, 'number'): cad.sx.value(p, 'name') for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    assert pins == dict(zip(map(str, range(1, 9)), ['S', 'S', 'S', 'G', 'D', 'D', 'D', 'D']))
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    extra = {}
    unmatched_extras(extras_dict={KEY: extra})
    assert [extra['pins'][f'pin_{i}']['name'] for i in range(1, 9)] == list(pins.values())
    assert extra['dimensions_mm'] == {'length': 4.9, 'width': 3.9}


def test_recheck_disables_fallback(monkeypatch):
    directory, _, part, _ = generated()
    row = copy.deepcopy(decisions()[KEY])
    row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert part['kicad']['allow_project_fallback'] is False
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']


def test_stacked_pins_export_as_connected_nets(tmp_path):
    cli = shutil.which('kicad-cli')
    if not cli:
        pytest.skip('KiCad CLI unavailable')
    _, _, _, symbol = generated()
    symbol[1] = cad.sx.q('Test:AP4435GM')
    for unit in cad.sx.children(symbol, 'symbol'):
        unit[1] = cad.sx.q(str(unit[1]).replace(KEY + '_', 'AP4435GM_'))
    root = str(uuid.uuid4())
    labels = ' '.join(f'(label "{name}" (at {x} {y} 0) (effects (font (size 1.27 1.27))) (uuid "{uuid.uuid4()}"))'
                      for name, x, y in [('SOURCE', 102.54, 105.08), ('DRAIN', 102.54, 94.92), ('GATE', 94.92, 100)])
    schematic = f'''(kicad_sch (version 20250114) (generator "test") (uuid "{root}") (paper "A4")
      (lib_symbols {cad.sx.dumps(symbol)}) {labels}
      (symbol (lib_id "Test:AP4435GM") (at 100 100 0) (unit 1) (in_bom yes) (on_board yes) (dnp no)
        (uuid "{uuid.uuid4()}") (property "Reference" "Q1" (at 105 100 0) (effects (font (size 1.27 1.27))))
        (property "Value" "AP4435GM" (at 105 102 0) (effects (font (size 1.27 1.27))))
        (instances (project "stacked" (path "/{root}" (reference "Q1") (unit 1))))) (embedded_fonts no))'''
    source, output = tmp_path / 'stacked.kicad_sch', tmp_path / 'stacked.net'
    source.write_text(schematic, encoding='utf8')
    subprocess.run([cli, 'sch', 'export', 'netlist', '--output', str(output), str(source)], check=True, capture_output=True)
    netlist = cad.sx.parse(output.read_text(encoding='utf8'))
    nets = cad.sx.child(netlist, 'nets')
    result = {cad.sx.value(n, 'name'): {cad.sx.value(node, 'pin') for node in cad.sx.children(n, 'node')}
              for n in cad.sx.children(nets, 'net')}
    assert result == {'/SOURCE': {'1', '2', '3'}, '/GATE': {'4'}, '/DRAIN': {'5', '6', '7', '8'}}
