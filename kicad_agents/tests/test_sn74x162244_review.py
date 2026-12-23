from pathlib import Path
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

BASE='electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_'
KEYS=[BASE+'sn74abt162244dggr',BASE+'sn74lvth162244dggr']
NAMES=['~{1OE}','1Y1','1Y2','GND','1Y3','1Y4','VCC','2Y1','2Y2','GND','2Y3','2Y4','3Y1','3Y2','GND','3Y3','3Y4','VCC','4Y1','4Y2','GND','4Y3','4Y4','~{4OE}','~{3OE}','4A4','4A3','GND','4A2','4A1','VCC','3A4','3A3','GND','3A2','3A1','2A4','2A3','GND','2A2','2A1','VCC','1A4','1A3','GND','1A2','1A1','~{2OE}']

@pytest.mark.parametrize('key',KEYS)
def test_buffer_generated_pinout_and_rebuild(key,tmp_path):
    from working_oomp_populate_kicad import add_kicad_details
    parts={key:{}}
    apply_reviewed_masters(parts)
    assert parts[key]['kicad_symbol_variant']=='ti_sn74x162244'
    directory=Path('parts')/key/'data/kicad'
    root=cad.sx.parse((directory/(key+'.kicad_sym')).read_text(encoding='utf8'))
    sym,=cad.sx.children(root,'symbol')
    pins={str(cad.sx.value(p,'number')):(str(cad.sx.value(p,'name')),str(p[1])) for u in cad.sx.children(sym,'symbol') for p in cad.sx.children(u,'pin')}
    assert [pins[str(i)][0] for i in range(1,49)]==NAMES
    assert all(t==('tri_state' if n[1]=='Y' else 'input') for n,t in pins.values() if len(n)==3 and n[0].isdigit() and n[1] in 'AY')
    assert all(pins[str(i)][1]=='input' for i in (1,24,25,48))
    part=yaml.safe_load((cad.ROOT/'parts'/key/'working.yaml').read_text(encoding='utf8'))
    add_kicad_details(part)
    new=tmp_path/key; new.mkdir(); (new/'working.yaml').write_text(yaml.safe_dump(part),encoding='utf8')
    masters=cad.Masters(); history={key:{'symbols':['Device:R'],'footprints':['MountingHole:MountingHole_3mm']}}
    manifest=cad.build_part(new,masters,history)
    assert manifest['status']=='complete' and cad.library_current(part,new,masters,history)
    assert {a['kind'] for a in manifest['assets']}=={'symbol','machine_solder'}
    assert part['kicad']['allow_project_fallback'] is False

def test_buffer_rejects_changed_master():
    symbol=cad.Masters().symbol('74xx:MC74LCX16245DT')
    pin=next(p for u in cad.sx.children(symbol,'symbol') for p in cad.sx.children(u,'pin'))
    cad.sx.child(pin,'name')[1]=cad.sx.q('changed')
    with pytest.raises(ValueError,match='reviewed 48-pin transceiver master'):
        cad.ti_sn74x162244_symbol(symbol)
