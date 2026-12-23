import json

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad


@pytest.mark.parametrize('key,master,pin_names', [
    ('electronic_ic_driver_half_bridge_gate_driver_dip_8_infineon_ir2101pbf', 'Driver_FET:IR2101', ['VCC', 'HIN', 'LIN', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('electronic_ic_driver_self_oscillating_half_bridge_driver_dip_8_infineon_ir2153pbf', 'Driver_FET:IR2153', ['VCC', 'RT', 'CT', 'COM', 'LO', 'VS', 'HO', 'VB']),
])
def test_generated_assets_and_pinout(key, master, pin_names):
    directory = cad.ROOT / 'parts' / key
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete'
    assert 'kicad_land_pattern' not in part
    assert part['kicad']['allow_project_fallback'] is False
    assert {(a['kind'], a['source']) for a in manifest['assets']} == {
        ('symbol', master),
        ('machine_solder', 'Package_DIP:DIP-8_W7.62mm'),
        ('hand_solder', 'Package_DIP:DIP-8_W7.62mm')}
    for asset in manifest['assets']:
        obj = cad.sx.parse((directory / 'data/kicad' / asset['file']).read_text(encoding='utf8'))
        if asset['kind'] == 'symbol':
            symbol = cad.sx.children(obj, 'symbol')[0]
            pins = {cad.sx.value(p, 'number'): cad.sx.value(p, 'name') for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
            assert pins == {str(n): name for n, name in enumerate(pin_names, 1)}
        else:
            pads = cad.sx.children(obj, 'pad')
            assert len(pads) == 8
            assert all(float(cad.sx.child(p, 'drill')[1]) == 0.8 for p in pads)
    assert cad.library_current(part, directory)
