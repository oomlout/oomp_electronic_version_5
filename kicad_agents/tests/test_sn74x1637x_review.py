from pathlib import Path
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters

KEYS=['electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_texas_instruments_sn74alvch16374dggr','electronic_ic_logic_16_bit_d_type_transparent_latch_tri_state_tssop_48_texas_instruments_sn74lvth16373dggr']
NAMES=['~{1OE}','1Q1','1Q2','GND','1Q3','1Q4','VCC','1Q5','1Q6','GND','1Q7','1Q8','2Q1','2Q2','GND','2Q3','2Q4','VCC','2Q5','2Q6','GND','2Q7','2Q8','~{2OE}',None,'2D8','2D7','GND','2D6','2D5','VCC','2D4','2D3','GND','2D2','2D1','1D8','1D7','GND','1D6','1D5','VCC','1D4','1D3','GND','1D2','1D1',None]

@pytest.mark.parametrize('key',KEYS)
def test_storage_generated_pinout_and_rebuild(key,tmp_path):
    edge=key.endswith("sn74alvch16374dggr")
    from working_oomp_populate_kicad import add_kicad_details
    parts={key:{}}
    apply_reviewed_masters(parts)
    assert parts[key]['kicad_symbol_variant']==('ti_sn74alvch16374' if edge else 'ti_sn74lvth16373')
    directory=Path('parts')/key/'data/kicad'
    root=cad.sx.parse((directory/(key+'.kicad_sym')).read_text(encoding='utf8'))
    sym,=cad.sx.children(root,'symbol')
    pins={str(cad.sx.value(p,'number')):(str(cad.sx.value(p,'name')),str(p[1])) for u in cad.sx.children(sym,'symbol') for p in cad.sx.children(u,'pin')}
    names=NAMES.copy(); names[24]='2CLK' if edge else '2LE'; names[47]='1CLK' if edge else '1LE'
    assert [pins[str(i)][0] for i in range(1,49)]==names
    shapes={str(cad.sx.value(p,'number')):str(p[2]) for u in cad.sx.children(sym,'symbol') for p in cad.sx.children(u,'pin')}
    assert all(shapes[str(i)]==('clock' if edge else 'line') for i in (25,48))
    assert all(t==('tri_state' if n[1]=='Q' else 'input') for n,t in pins.values() if len(n)==3 and n[0].isdigit() and n[1] in 'DQ')
    assert all(pins[str(i)][1]=='input' for i in (1,24,25,48))
    part=yaml.safe_load((cad.ROOT/'parts'/key/'working.yaml').read_text(encoding='utf8'))
    add_kicad_details(part)
    new=tmp_path/key; new.mkdir(); (new/'working.yaml').write_text(yaml.safe_dump(part),encoding='utf8')
    masters=cad.Masters(); history={key:{'symbols':['Device:R'],'footprints':['MountingHole:MountingHole_3mm']}}
    manifest=cad.build_part(new,masters,history)
    assert manifest['status']=='complete' and cad.library_current(part,new,masters,history)
    assert {a['kind'] for a in manifest['assets']}=={'symbol','machine_solder'}
    assert part['kicad']['allow_project_fallback'] is False

def test_storage_rejects_changed_master():
    symbol=cad.Masters().symbol('74xx:MC74LCX16245DT')
    pin=next(p for u in cad.sx.children(symbol,'symbol') for p in cad.sx.children(u,'pin'))
    cad.sx.child(pin,'name')[1]=cad.sx.q('changed')
    with pytest.raises(ValueError,match='reviewed 48-pin transceiver master'):
        cad.ti_sn74x1637x_symbol(symbol,True)
