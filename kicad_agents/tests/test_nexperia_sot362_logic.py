from pathlib import Path
import pytest
import yaml
from kicad_agents import kicad_library_agent as cad

CASES=[
 ('electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_nexperia_74lvc16244adgg_118','buffer', ['~{1OE}','1Y0','1Y1','GND','1Y2','1Y3','VCC','2Y0','2Y1','GND','2Y2','2Y3','3Y0','3Y1','GND','3Y2','3Y3','VCC','4Y0','4Y1','GND','4Y2','4Y3','~{4OE}','~{3OE}','4A3','4A2','GND','4A1','4A0','VCC','3A3','3A2','GND','3A1','3A0','2A3','2A2','GND','2A1','2A0','VCC','1A3','1A2','GND','1A1','1A0','~{2OE}']),
 ('electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_nexperia_74lvc162245adgg_11','transceiver',['1DIR','1B0','1B1','GND','1B2','1B3','VCC','1B4','1B5','GND','1B6','1B7','2B0','2B1','GND','2B2','2B3','VCC','2B4','2B5','GND','2B6','2B7','2DIR','~{2OE}','2A7','2A6','GND','2A5','2A4','VCC','2A3','2A2','GND','2A1','2A0','1A7','1A6','GND','1A5','1A4','VCC','1A3','1A2','GND','1A1','1A0','~{1OE}']),
 ('electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_nexperia_74lvc16374adgg_118','flipflop',['~{1OE}','1Q0','1Q1','GND','1Q2','1Q3','VCC','1Q4','1Q5','GND','1Q6','1Q7','2Q0','2Q1','GND','2Q2','2Q3','VCC','2Q4','2Q5','GND','2Q6','2Q7','~{2OE}','2CP','2D7','2D6','GND','2D5','2D4','VCC','2D3','2D2','GND','2D1','2D0','1D7','1D6','GND','1D5','1D4','VCC','1D3','1D2','GND','1D1','1D0','1CP'])]

@pytest.mark.parametrize('key,family,names',CASES)
def test_generated_and_fresh_rebuild(key,family,names,tmp_path):
    from working_oomp_populate_kicad import add_kicad_details
    directory=Path('parts')/key/'data/kicad'
    root=cad.sx.parse((directory/(key+'.kicad_sym')).read_text(encoding='utf8'))
    sym,=cad.sx.children(root,'symbol')
    pins={str(cad.sx.value(p,'number')):(str(cad.sx.value(p,'name')),str(p[1]),str(p[2])) for u in cad.sx.children(sym,'symbol') for p in cad.sx.children(u,'pin')}
    assert [pins[str(i)][0] for i in range(1,49)]==names
    for name,typ,shape in pins.values():
        if len(name)==3 and name[0].isdigit() and name[1] in 'ABDYQ':
            assert typ==('bidirectional' if family=='transceiver' else 'tri_state' if name[1] in 'YQ' else 'input')
    if family=='flipflop': assert all(pins[str(i)][2]=='clock' for i in (25,48))
    part=yaml.safe_load((cad.ROOT/'parts'/key/'working.yaml').read_text(encoding='utf8'))
    add_kicad_details(part)
    new=tmp_path/key; new.mkdir(); (new/'working.yaml').write_text(yaml.safe_dump(part),encoding='utf8')
    masters=cad.Masters(); history={key:{'symbols':['Device:R'],'footprints':['MountingHole:MountingHole_3mm']}}
    manifest=cad.build_part(new,masters,history)
    assert manifest['status']=='complete' and cad.library_current(part,new,masters,history)
    assert {a['kind'] for a in manifest['assets']}=={'symbol','machine_solder'}
    assert part['kicad']['allow_project_fallback'] is False

@pytest.mark.parametrize('family',['buffer','transceiver','flipflop'])
def test_changed_master_rejected(family):
    symbol=cad.Masters().symbol('74xx:MC74LCX16245DT')
    pin=next(p for u in cad.sx.children(symbol,'symbol') for p in cad.sx.children(u,'pin'))
    cad.sx.child(pin,'name')[1]=cad.sx.q('changed')
    with pytest.raises(ValueError,match='reviewed 48-pin transceiver master'):
        cad.nexperia_sot362_logic_symbol(symbol,family)
