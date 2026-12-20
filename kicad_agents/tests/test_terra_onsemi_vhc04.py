"""Verify the 74VHC04 selection against onsemi's connection diagram."""
from pathlib import Path

import pytest
import yaml

import working_oomp_populate_ic_extra
from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_library_agent import Masters, build_part

PART = 'electronic_ic_logic_hex_inverter_tssop_14_onsemi_74vhc04mtcx'


def test_vhc04_gate_pairs_supplies_and_package(tmp_path):
    try:
        masters = Masters()
    except FileNotFoundError as error:
        pytest.skip(str(error))
    root = Path(__file__).resolve().parents[2]
    part = yaml.safe_load((root / 'parts' / PART / 'working.yaml').read_text(encoding='utf-8'))
    working_oomp_populate_ic_extra.main(extras_dict={PART: part})
    directory = tmp_path / PART
    directory.mkdir()
    (directory / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    manifest = build_part(directory, masters=masters, candidates={})
    assert manifest['status'] == 'complete'
    symbol_asset = next(asset for asset in manifest['assets'] if asset['kind'] == 'symbol')
    library = sx.parse((directory / 'data/kicad' / symbol_asset['file']).read_text(encoding='utf-8'))
    symbol = sx.children(library, 'symbol')[0]
    units = []
    for unit in sx.children(symbol, 'symbol'):
        pins = {(str(sx.child(pin, 'number')[1]), str(pin[1]), str(pin[2]))
                for pin in sx.children(unit, 'pin')}
        if pins:
            units.append(pins)
    assert units == [
        {('1', 'input', 'line'), ('2', 'output', 'inverted')},
        {('3', 'input', 'line'), ('4', 'output', 'inverted')},
        {('5', 'input', 'line'), ('6', 'output', 'inverted')},
        {('8', 'output', 'inverted'), ('9', 'input', 'line')},
        {('10', 'output', 'inverted'), ('11', 'input', 'line')},
        {('12', 'output', 'inverted'), ('13', 'input', 'line')},
        {('7', 'power_in', 'line'), ('14', 'power_in', 'line')},
    ]
    assert sx.property_value(symbol, 'Datasheet') == part['datasheet_url']
    assert sx.property_value(symbol, 'Description') == part['kicad_symbol_metadata']['Description']
    footprint = next(asset for asset in manifest['assets'] if asset['kind'] == 'machine_solder')
    assert footprint['source'] == 'Package_SO:TSSOP-14_4.4x5mm_P0.65mm'
    parsed = sx.parse((directory / 'data/kicad' / footprint['file']).read_text(encoding='utf-8'))
    pads = {str(pad[1]): (float(sx.child(pad, 'at')[1]), float(sx.child(pad, 'at')[2]))
            for pad in sx.children(parsed, 'pad')}
    assert set(pads) == {str(i) for i in range(1, 15)}
    assert pads['1'][0] < 0 < pads['14'][0]
    assert pads['1'][1] < pads['7'][1] and pads['14'][1] < pads['8'][1]
    assert abs(pads['2'][1] - pads['1'][1]) == pytest.approx(0.65)


@pytest.mark.parametrize('part_id,expected', [
    ('electronic_ic_logic_hex_schmitt_trigger_inverter_tssop_14_onsemi_74lcx14mtcx', 'inverter'),
    ('electronic_ic_logic_hex_schmitt_trigger_inverter_tssop_14_onsemi_74vhc14mtcx', 'inverter'),
    ('electronic_ic_logic_quad_2_input_or_gate_tssop_14_onsemi_74vhc32mtcx', 'or'),
    ('electronic_ic_logic_quad_bus_buffer_tri_state_tssop_14_onsemi_74vhc125mtcx', 'buffer'),
])
def test_onsemi_gate_and_control_mapping(tmp_path, part_id, expected):
    try:
        masters = Masters()
    except FileNotFoundError as error:
        pytest.skip(str(error))
    root = Path(__file__).resolve().parents[2]
    part = yaml.safe_load((root / 'parts' / part_id / 'working.yaml').read_text(encoding='utf-8'))
    working_oomp_populate_ic_extra.main(extras_dict={part_id: part})
    directory = tmp_path / part_id
    directory.mkdir()
    (directory / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    manifest = build_part(directory, masters=masters, candidates={})
    assert manifest['status'] == 'complete'
    asset = next(a for a in manifest['assets'] if a['kind'] == 'symbol')
    symbol = sx.children(sx.parse((directory / 'data/kicad' / asset['file']).read_text(encoding='utf-8')), 'symbol')[0]
    units = [{(str(sx.child(pin, 'number')[1]), str(pin[1]), str(pin[2]))
              for pin in sx.children(unit, 'pin')} for unit in sx.children(symbol, 'symbol')]
    units = [unit for unit in units if unit]
    power = {('7', 'power_in', 'line'), ('14', 'power_in', 'line')}
    assert power in units
    if expected == 'inverter':
        for inp, out in [('1', '2'), ('3', '4'), ('5', '6'), ('9', '8'), ('11', '10'), ('13', '12')]:
            assert {(inp, 'input', 'line'), (out, 'output', 'inverted')} in units
    elif expected == 'or':
        for a, b, out in [('1', '2', '3'), ('4', '5', '6'), ('9', '10', '8'), ('12', '13', '11')]:
            assert {(a, 'input', 'line'), (b, 'input', 'line'), (out, 'output', 'line')} in units
    else:
        for enable, inp, out in [('1', '2', '3'), ('4', '5', '6'), ('10', '9', '8'), ('13', '12', '11')]:
            assert {(enable, 'input', 'inverted'), (inp, 'input', 'line'), (out, 'tri_state', 'line')} in units
    assert sx.property_value(symbol, 'Datasheet') == part['datasheet_url']
    assert sx.property_value(symbol, 'Description') == part['kicad_symbol_metadata']['Description']
    assert next(a for a in manifest['assets'] if a['kind'] == 'machine_solder')['source'] == 'Package_SO:TSSOP-14_4.4x5mm_P0.65mm'
