import json

import pytest
import yaml

from kicad_agents import kicad_library_agent as cad


@pytest.mark.parametrize('key', [
    'electronic_diode_bridge_rectifier_db_mdd_microdiode_semiconductor_db107',
    'electronic_diode_bridge_rectifier_dbs_mdd_microdiode_semiconductor_db107s',
])
def test_bridge_symbol_matches_manufacturer_and_is_unbound(key):
    directory = cad.ROOT / 'parts' / key
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    asset, = manifest['assets']
    assert asset['kind'] == 'symbol' and asset['source'] == 'Device:D_Bridge_+-AA'
    library = cad.sx.parse((directory / 'data/kicad' / asset['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(library, 'symbol')
    pins = [p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')]
    assert {str(cad.sx.value(p, 'number')): str(cad.sx.value(p, 'name')) for p in pins} == {'1': '+', '2': '-', '3': '', '4': ''}
    assert all(str(p[1]) == 'passive' for p in pins)
    footprint, = [p for p in cad.sx.children(symbol, 'property') if str(p[1]) == 'Footprint']
    assert not str(footprint[2])
