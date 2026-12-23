import copy
import json
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_unmatched_extra import main as unmatched_extras

KEY = 'electronic_sensor_tcrt5000_4_pin_vishay_tcrt5000l'
MASTER = 'Sensor_Proximity:CNY70'
EXPECTED = {'1': ('C','open_collector'), '2': ('E','open_emitter'), '3': ('K','passive'), '4': ('A','passive')}

def pins(symbol):
    return {cad.sx.value(p,'number'): (cad.sx.value(p,'name'),str(p[1])) for u in cad.sx.children(symbol,'symbol') for p in cad.sx.children(u,'pin')}

def test_generated_symbol_and_population():
    d = cad.ROOT/'parts'/KEY
    part = yaml.safe_load((d/'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((d/'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'partial_approved'
    assert [(a['kind'],a['source']) for a in manifest['assets']] == [('symbol',MASTER)]
    assert part['kicad']['allow_project_fallback'] is False
    assert cad.library_current(part,d)
    lib = cad.sx.parse((d/'data/kicad'/manifest['assets'][0]['file']).read_text(encoding='utf8'))
    symbol, = cad.sx.children(lib,'symbol')
    assert pins(symbol) == EXPECTED
    assert cad.sx.property_value(symbol,'Footprint') == ''
    extra = {}; unmatched_extras(extras_dict={KEY:extra})
    assert [extra['pins'][f'pin_{i}']['name'] for i in range(1,5)] == ['C','E','K','A']
    assert extra['dimensions_mm'] == {'length':10.2,'width':5.8}

def test_changed_master_is_rejected():
    symbol = cad.Masters().symbol(MASTER)
    pin = next(p for u in cad.sx.children(symbol,'symbol') for p in cad.sx.children(u,'pin'))
    pin[1] = cad.sx.Atom('input')
    with pytest.raises(ValueError,match='reviewed CNY70 master pinout'):
        cad.vishay_tcrt5000l_symbol(symbol)

def test_recheck_blocks_assets(monkeypatch):
    d = cad.ROOT/'parts'/KEY
    part = yaml.safe_load((d/'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY]); row.update(decision='recheck',symbol='',asset_digest='')
    monkeypatch.setitem(decisions(),KEY,row)
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part,cad.Masters(),{})[0]['symbol']
