"""MAX31856 pin types and package against Maxim datasheet pp. 10, 27, 29."""
import copy
from pathlib import Path

import pytest
import yaml

import working_oomp_populate_ic_extra
from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_library_agent import Masters, build_part, library_current

PART = 'electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856'


def test_max31856_pinout_and_bias_override(tmp_path):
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
    assert asset['pin_electrical_types'] == {'2': 'output'}
    symbol = sx.children(sx.parse((folder / 'data/kicad' / asset['file']).read_text(encoding='utf-8')), 'symbol')[0]
    pins = {str(sx.child(pin, 'number')[1]): (str(sx.child(pin, 'name')[1]), str(pin[1]))
            for unit in sx.children(symbol, 'symbol') for pin in sx.children(unit, 'pin')}
    assert pins == {
        '1': ('AGND', 'power_in'), '2': ('BIAS', 'output'), '3': ('T-', 'input'),
        '4': ('T+', 'input'), '5': ('AVDD', 'power_in'), '6': ('DNC', 'no_connect'),
        '7': ('~{DRDY}', 'output'), '8': ('DVDD', 'power_in'), '9': ('~{CS}', 'input'),
        '10': ('SCK', 'input'), '11': ('SDO', 'output'), '12': ('SDI', 'input'),
        '13': ('~{FAULT}', 'output'), '14': ('DGND', 'power_in'),
    }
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
    assert library_current(part, folder, masters=masters, candidates={})
    changed = copy.deepcopy(part)
    changed['kicad_pin_electrical_types'] = {'2': 'input'}
    assert not library_current(changed, folder, masters=masters, candidates={})
    changed['kicad_pin_electrical_types'] = {'99': 'output'}
    (folder / 'working.yaml').write_text(yaml.safe_dump(changed), encoding='utf-8')
    with pytest.raises(ValueError, match='exactly one'):
        build_part(folder, masters=masters, candidates={})
