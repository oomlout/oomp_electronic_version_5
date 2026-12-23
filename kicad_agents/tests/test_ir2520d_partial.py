import copy
import json
import pytest
import yaml

from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_unmatched_extra import main as unmatched_extras

KEY = 'electronic_ic_driver_fluorescent_ballast_controller_dip_8_infineon_ir2520dpbf'
MASTER = 'Driver_FET:IR2153'
EXPECTED = {'1': ('VCC', 'power_in'), '2': ('COM', 'power_in'),
            '3': ('FMIN', 'passive'), '4': ('VCO', 'passive'),
            '5': ('LO', 'output'), '6': ('VS', 'passive'),
            '7': ('HO', 'output'), '8': ('VB', 'passive')}


def pins(symbol):
    return {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}


def test_generated_symbol_and_durable_population():
    directory = cad.ROOT / 'parts' / KEY
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete'
    assert {(a['kind'], a['source']) for a in manifest['assets']} == {
        ('symbol', MASTER), ('machine_solder', 'Package_DIP:DIP-8_W7.62mm'),
        ('hand_solder', 'Package_DIP:DIP-8_W7.62mm')}
    assert 'kicad_land_pattern' not in part
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part, directory)
    lib = cad.sx.parse((directory / 'data/kicad' / manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(lib, 'symbol')
    assert pins(symbol) == EXPECTED
    assert next(p[2] for p in cad.sx.children(symbol, 'property') if p[1] == 'Footprint') == 'OOMP_MachineSolder:' + KEY
    for asset in manifest['assets']:
        if asset['kind'] != 'symbol':
            fp = cad.sx.parse((directory / 'data/kicad' / asset['file']).read_text(encoding='utf8'))
            assert len(cad.sx.children(fp, 'pad')) == 8
            assert all(float(cad.sx.child(p, 'drill')[1]) == 0.8 for p in cad.sx.children(fp, 'pad'))
    generated = {}
    unmatched_extras(extras_dict={KEY: generated})
    assert [generated['pins'][f'pin_{n}']['name'] for n in range(1, 9)] == ['VCC', 'COM', 'FMIN', 'VCO', 'LO', 'VS', 'HO', 'VB']
    assert generated['dimensions_mm'] == {'length': 9.88, 'width': 6.605}


def test_symbol_transform_rejects_changed_master():
    symbol = cad.Masters().symbol(MASTER)
    pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin') if cad.sx.value(p, 'number') == '3')
    pin[1] = cad.sx.Atom('input')
    with pytest.raises(ValueError, match='reviewed IR2153'):
        cad.infineon_ir2520d_symbol(symbol)


def test_recheck_holds_symbol_and_disables_fallback(monkeypatch):
    part = yaml.safe_load((cad.ROOT / 'parts' / KEY / 'working.yaml').read_text(encoding='utf8'))
    row = dict(id=KEY, decision='recheck', symbol='', machine_solder='', hand_solder='', asset_digest='', reason='')
    monkeypatch.setitem(decisions(), KEY, row)
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part, cad.Masters(), {})[0]['symbol']
