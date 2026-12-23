import json

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad


@pytest.mark.parametrize('key', [
    'electronic_diode_schottky_dual_common_cathode_to_220_onsemi_mbr1545ctg',
    'electronic_diode_schottky_dual_common_cathode_to_220_stmicroelectronics_stps20s100ct',
    'electronic_diode_schottky_dual_common_cathode_to_247s_vishay_intertech_vs_mbr6045wt_n3',
])
def test_common_cathode_symbol_is_unbound_and_current(key):
    directory = cad.ROOT / 'parts' / key
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    asset, = manifest['assets']
    assert asset['kind'] == 'symbol'
    assert asset['source'] == 'Device:D_Schottky_Dual_CommonCathode_AKA'
    library = cad.sx.parse((directory / 'data/kicad' / asset['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    pins = [p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')]
    assert {str(cad.sx.value(p, 'number')): str(cad.sx.value(p, 'name')) for p in pins} == {'1': 'A', '2': 'K', '3': 'A'}
    assert all(str(p[1]) == 'passive' for p in pins)
    footprint, = [p for p in cad.sx.children(symbol, 'property') if str(p[1]) == 'Footprint']
    assert not str(footprint[2])
