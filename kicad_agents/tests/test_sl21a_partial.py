import copy
import json
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_unmatched_extra import main as unmatched_extras

KEY = 'electronic_ic_controller_usb_hub_controller_4_port_sop_16_corechips_sl21a'
MASTER = '74xx:74HC595'
EXPECTED = {str(i): (name, typ) for i, (name, typ) in enumerate([
    ('DM4','bidirectional'),('DP4','bidirectional'),('DM3','bidirectional'),('DP3','bidirectional'),
    ('DM2','bidirectional'),('DP2','bidirectional'),('DM1','bidirectional'),('DP1','bidirectional'),
    ('UDM','bidirectional'),('UDP','bidirectional'),('VCC5','power_in'),('VSS','power_in'),
    ('VDD33','power_out'),('VDD18','power_out'),('XOUT','output'),('XIN','input')], 1)}

def pins(symbol):
    return {cad.sx.value(p,'number'): (cad.sx.value(p,'name'),str(p[1]))
            for u in cad.sx.children(symbol,'symbol') for p in cad.sx.children(u,'pin')}

def test_generated_partial_and_population():
    d = cad.ROOT / 'parts' / KEY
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
    extra = {}
    unmatched_extras(extras_dict={KEY:extra})
    assert [extra['pins'][f'pin_{i}']['name'] for i in range(1,17)] == [EXPECTED[str(i)][0] for i in range(1,17)]

def test_changed_master_is_rejected():
    symbol = cad.Masters().symbol(MASTER)
    pin = next(p for u in cad.sx.children(symbol,'symbol') for p in cad.sx.children(u,'pin'))
    pin[1] = cad.sx.Atom('passive')
    with pytest.raises(ValueError,match='reviewed 595 master pinout'):
        cad.corechips_sl21a_symbol(symbol)

def test_recheck_blocks_symbol(monkeypatch):
    d = cad.ROOT/'parts'/KEY
    part = yaml.safe_load((d/'working.yaml').read_text(encoding='utf8'))
    row = copy.deepcopy(decisions()[KEY]); row.update(decision='recheck',symbol='',asset_digest='')
    monkeypatch.setitem(decisions(),KEY,row)
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert not cad.select_sources(part,cad.Masters(),{})[0]['symbol']
