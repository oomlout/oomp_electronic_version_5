import json

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad


@pytest.mark.parametrize('name', ['ir2110', 'ir2112', 'ir2113'])
def test_exact_generated_part(name):
    directory = cad.ROOT / 'parts' / f'electronic_ic_driver_half_bridge_gate_driver_dip_14_infineon_{name}pbf'
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete'
    assert 'kicad_land_pattern' not in part
    assert part['kicad']['allow_project_fallback'] is False
    assert {(a['kind'], a['source']) for a in manifest['assets']} == {
        ('symbol', 'Driver_FET:' + name.upper()),
        ('machine_solder', 'Package_DIP:DIP-14_W7.62mm'),
        ('hand_solder', 'Package_DIP:DIP-14_W7.62mm')}
    for asset in manifest['assets']:
        obj = cad.sx.parse((directory / 'data/kicad' / asset['file']).read_text(encoding='utf8'))
        if asset['kind'] == 'symbol':
            symbol = cad.sx.children(obj, 'symbol')[0]
            pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1]) for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
            names = ['LO', 'COM', 'VCC', 'NC', 'VS', 'VB', 'HO', 'NC', 'VDD', 'HIN', 'SD', 'LIN', 'VSS', 'NC']
            assert {n: value[0] for n, value in pins.items()} == {str(n): name for n, name in enumerate(names, 1)}
            assert all(pins[n][1] == 'no_connect' for n in ['4', '8', '14'])
        else:
            pads = cad.sx.children(obj, 'pad')
            assert len(pads) == 14
            assert all(float(cad.sx.child(p, 'drill')[1]) == 0.8 for p in pads)
    assert cad.library_current(part, directory)
