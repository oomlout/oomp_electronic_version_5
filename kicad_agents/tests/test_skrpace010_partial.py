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

MASTER = 'Switch:SW_Push'
KEY = 'electronic_switch_tactile_surface_mount_alps_alpine_skrpace010'
SWITRONIC = 'electronic_switch_tactile_surface_mount_switronic_it_1109s'
CASES = [(KEY, 'SKRPACE010', 'https://tech.alpsalpine.com/'),
         (SWITRONIC, 'IT-1109S', 'https://cdn.promelec.ru/')]


def symbol_pins(symbol):
    return {cad.sx.value(p, 'number'): tuple(str(v) for v in cad.sx.child(p, 'at')[1:])
            for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}


def generated_symbol(key, value, datasheet):
    d = cad.ROOT / 'parts' / key
    manifest = json.loads((d / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    part = yaml.safe_load((d / 'working.yaml').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'], a['source']) for a in manifest['assets']] == [('symbol', MASTER)]
    assert part['kicad']['allow_project_fallback'] is False and cad.library_current(part, d)
    lib = cad.sx.parse((d / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(lib, 'symbol')
    assert cad.sx.property_value(symbol, 'Footprint') == ''
    assert cad.sx.property_value(symbol, 'Value') == value
    assert 'four-terminal' in cad.sx.property_value(symbol, 'Description')
    assert cad.sx.property_value(symbol, 'Datasheet').startswith(datasheet)
    return symbol


@pytest.mark.parametrize('key,value,datasheet', CASES)
def test_manufacturer_physical_pairs(key, value, datasheet):
    symbol = generated_symbol(key, value, datasheet)
    assert symbol_pins(symbol) == {'1': ('-5.08', '0', '0'), '2': ('-5.08', '0', '0'),
                                    '3': ('5.08', '0', '180'), '4': ('5.08', '0', '180')}


def test_changed_master_rejected():
    symbol = cad.Masters().symbol(MASTER)
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin'))
    pin[1] = cad.sx.Atom('input')
    with pytest.raises(ValueError, match='reviewed SW_Push master'):
        cad.tactile_four_terminal_symbol(symbol)


@pytest.mark.parametrize('key,value,datasheet', CASES)
def test_stacked_physical_terminals_export_to_correct_nets(tmp_path, key, value, datasheet):
    cli = shutil.which('kicad-cli')
    if not cli:
        pytest.fail('KiCad CLI is required for the stacked-pin netlist check')
    symbol = generated_symbol(key, value, datasheet)
    symbol[1] = cad.sx.q('Test:SKRPACE010')
    for unit in cad.sx.children(symbol, 'symbol'):
        unit[1] = cad.sx.q(str(unit[1]).replace(key + '_', 'SKRPACE010_'))
    root = str(uuid.uuid4())
    labels = ' '.join(f'(label "{name}" (at {x} 100 0) (effects (font (size 1.27 1.27))) (uuid "{uuid.uuid4()}"))'
                      for name, x in [('SIDE_A', 94.92), ('SIDE_B', 105.08)])
    schematic = f'''(kicad_sch (version 20250114) (generator "test") (uuid "{root}") (paper "A4")
      (lib_symbols {cad.sx.dumps(symbol)}) {labels}
      (symbol (lib_id "Test:SKRPACE010") (at 100 100 0) (unit 1) (in_bom yes) (on_board yes) (dnp no)
        (uuid "{uuid.uuid4()}") (property "Reference" "SW1" (at 105 100 0) (effects (font (size 1.27 1.27))))
        (property "Value" "SKRPACE010" (at 105 102 0) (effects (font (size 1.27 1.27))))
        (instances (project "stacked" (path "/{root}" (reference "SW1") (unit 1))))) (embedded_fonts no))'''
    source, output = tmp_path / 'stacked.kicad_sch', tmp_path / 'stacked.net'
    source.write_text(schematic, encoding='utf8')
    subprocess.run([cli, 'sch', 'export', 'netlist', '--output', str(output), str(source)], check=True, capture_output=True)
    netlist = cad.sx.parse(output.read_text(encoding='utf8'))
    nets = cad.sx.child(netlist, 'nets')
    result = {cad.sx.value(n, 'name'): {cad.sx.value(node, 'pin') for node in cad.sx.children(n, 'node')}
              for n in cad.sx.children(nets, 'net')}
    assert result == {'/SIDE_A': {'1', '2'}, '/SIDE_B': {'3', '4'}}


@pytest.mark.parametrize('key,value,datasheet', CASES)
def test_recheck_disables_fallback(monkeypatch, key, value, datasheet):
    d = cad.ROOT / 'parts' / key
    part = yaml.safe_load((d / 'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[key]); row.update(decision='recheck', symbol='', asset_digest='')
    monkeypatch.setitem(decisions(), key, row)
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
