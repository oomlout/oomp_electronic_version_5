"""Check the AD8694 TSSOP selection against Analog Devices Rev. F figs. 4, 36."""
from pathlib import Path

import pytest
import yaml

import working_oomp_populate_ic_extra
from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_library_agent import Masters, build_part

PART = 'electronic_ic_amplifier_operational_amplifier_quad_rail_to_rail_tssop_14_analog_devices_ad8694aruz_reel'


def test_ad8694_amplifier_pinout_and_tssop(tmp_path):
    try:
        masters = Masters()
    except FileNotFoundError as error:
        pytest.skip(str(error))
    root = Path(__file__).resolve().parents[2]
    part = yaml.safe_load((root / 'parts' / PART / 'working.yaml').read_text(encoding='utf-8'))
    working_oomp_populate_ic_extra.main(extras_dict={PART: part})
    folder = tmp_path / PART
    folder.mkdir()
    (folder / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    manifest = build_part(folder, masters=masters, candidates={})
    assert manifest['status'] == 'complete'
    asset = next(a for a in manifest['assets'] if a['kind'] == 'symbol')
    symbol = sx.children(sx.parse((folder / 'data/kicad' / asset['file']).read_text(encoding='utf-8')), 'symbol')[0]
    units = [{(str(sx.child(pin, 'number')[1]), str(sx.child(pin, 'name')[1]), str(pin[1]))
              for pin in sx.children(unit, 'pin')} for unit in sx.children(symbol, 'symbol')]
    assert [unit for unit in units if unit] == [
        {('1', '', 'output'), ('2', '-', 'input'), ('3', '+', 'input')},
        {('5', '+', 'input'), ('6', '-', 'input'), ('7', '', 'output')},
        {('8', '', 'output'), ('9', '-', 'input'), ('10', '+', 'input')},
        {('12', '+', 'input'), ('13', '-', 'input'), ('14', '', 'output')},
        {('4', 'V+', 'power_in'), ('11', 'V-', 'power_in')},
    ]
    assert sx.property_value(symbol, 'Datasheet') == part['datasheet_url']
    assert sx.property_value(symbol, 'Description') == part['kicad_symbol_metadata']['Description']
    asset = next(a for a in manifest['assets'] if a['kind'] == 'machine_solder')
    assert asset['source'] == 'Package_SO:TSSOP-14_4.4x5mm_P0.65mm'
    footprint = sx.parse((folder / 'data/kicad' / asset['file']).read_text(encoding='utf-8'))
    pads = {str(p[1]): (float(sx.child(p, 'at')[1]), float(sx.child(p, 'at')[2])) for p in sx.children(footprint, 'pad')}
    assert set(pads) == {str(i) for i in range(1, 15)}
    assert pads['1'][0] < 0 < pads['14'][0]
    assert pads['1'][1] < pads['7'][1] and pads['14'][1] < pads['8'][1]
    assert abs(pads['2'][1] - pads['1'][1]) == pytest.approx(0.65)
