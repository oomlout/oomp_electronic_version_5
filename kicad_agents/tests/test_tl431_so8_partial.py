import copy
import json
import shutil
import subprocess
import uuid
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad

ROOT = 'electronic_ic_power_management_shunt_regulator_soic_8_'
KEYS = [ROOT + suffix for suffix in ('stmicroelectronics_tl431acdt', 'stmicroelectronics_tl431idt',
                                     'texas_instruments_tl431aidr', 'texas_instruments_tl431cdr',
                                     'texas_instruments_tlv431aidr')]

@pytest.mark.parametrize('key', KEYS)
def test_generated_symbol_and_retained_footprints_export_real_pad_nets(tmp_path, key):
    directory = cad.ROOT / 'parts' / key
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    completed = 'texas_instruments_' in key
    assert manifest['status'] == ('complete' if completed else 'partial_approved')
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    assets = {a['kind']: a for a in manifest['assets']}
    assert set(assets) == {'symbol', 'machine_solder', 'hand_solder'}
    assert assets['symbol']['source'] == 'Reference_Voltage:TL431D'
    lib = cad.sx.parse((directory / 'data/kicad' / assets['symbol']['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(lib, 'symbol')
    assert bool(cad.sx.property_value(symbol, 'Footprint')) == completed
    pins = [p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')]
    assert {cad.sx.value(p, 'number') for p in pins} == {'1', '2', '3', '6', '7', '8'}
    for kind in ('machine_solder', 'hand_solder'):
        fp = cad.sx.parse((directory / 'data/kicad' / assets[kind]['file']).read_text(encoding='utf8'))
        assert {str(p[1]) for p in cad.sx.children(fp, 'pad')} == set(map(str, range(1, 9)))
        if completed:
            pads = cad.sx.children(fp, 'pad')
            assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.95, .6) for p in pads)
            rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
            assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-3.7, -2.9)
            assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (3.7, 2.9)
    symbol[1] = cad.sx.q('Test:TL431D')
    for unit in cad.sx.children(symbol, 'symbol'):
        unit[1] = cad.sx.q(str(unit[1]).replace(key + '_', 'TL431D_'))
    root = str(uuid.uuid4())
    labels = ' '.join(f'(label "{name}" (at {x} {y} 0) (effects (font (size 1.27 1.27))) (uuid "{uuid.uuid4()}"))'
                      for name, x, y in [('ANODE', 97.46, 100), ('CATHODE', 102.54, 100), ('REF', 100, 97.46)])
    schematic = f'''(kicad_sch (version 20250114) (generator "test") (uuid "{root}") (paper "A4")
      (lib_symbols {cad.sx.dumps(symbol)}) {labels}
      (symbol (lib_id "Test:TL431D") (at 100 100 0) (unit 1) (in_bom yes) (on_board yes) (dnp no)
        (uuid "{uuid.uuid4()}") (property "Reference" "U1" (at 105 100 0) (effects (font (size 1.27 1.27))))
        (property "Value" "TL431D" (at 105 102 0) (effects (font (size 1.27 1.27))))
        (instances (project "stacked" (path "/{root}" (reference "U1") (unit 1))))) (embedded_fonts no))'''
    source, output = tmp_path / 'stacked.kicad_sch', tmp_path / 'stacked.net'
    source.write_text(schematic, encoding='utf8')
    cli = shutil.which('kicad-cli')
    assert cli, 'KiCad CLI required to verify stacked pins'
    subprocess.run([cli, 'sch', 'export', 'netlist', '--output', str(output), str(source)], check=True, capture_output=True)
    nets = cad.sx.child(cad.sx.parse(output.read_text(encoding='utf8')), 'nets')
    result = {cad.sx.value(n, 'name'): {cad.sx.value(node, 'pin') for node in cad.sx.children(n, 'node')}
              for n in cad.sx.children(nets, 'net')}
    assert result == {'/ANODE': {'2', '3', '6', '7'}, '/CATHODE': {'1'}, '/REF': {'8'}}

def test_master_guard_rejects_changed_pin():
    symbol = copy.deepcopy(cad.Masters().symbol('Reference_Voltage:TL431D'))
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin'))
    pin[1] = cad.sx.Atom('input')
    with pytest.raises(ValueError, match='reviewed TL431D master'):
        cad.tl431_so8_symbol(symbol)
