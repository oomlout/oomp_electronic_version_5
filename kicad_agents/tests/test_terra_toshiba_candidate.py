import copy
from pathlib import Path

import pytest
import yaml

from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_library_agent import Masters, build_part, library_current


PART = 'electronic_diode_tvs_sot_353_toshiba_df5a5_6lfu'


def test_toshiba_candidate_pin_mapping_metadata_and_cache(tmp_path):
    try:
        masters = Masters()
    except FileNotFoundError as error:
        pytest.skip(str(error))
    root = Path(__file__).resolve().parents[2]
    part = yaml.safe_load((root / 'parts' / PART / 'working.yaml').read_text(encoding='utf-8'))
    part.pop('kicad_review_blocked', None)
    part['kicad'] = {'symbol': 'Power_Protection:PESD3V3L4UG',
                     'machine_solder': 'Package_TO_SOT_SMD:SOT-353_SC-70-5', 'hand_solder': ''}
    part['kicad_symbol_metadata'] = {'Datasheet': 'https://example.test/toshiba.pdf',
                                     'Description': 'Toshiba four-line common-anode ESD array'}
    directory = tmp_path / PART
    directory.mkdir()
    (directory / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    manifest = build_part(directory, masters=masters, candidates={})
    assert manifest['status'] == 'complete'
    symbol_asset = next(asset for asset in manifest['assets'] if asset['kind'] == 'symbol')
    lib = sx.parse((directory / 'data/kicad' / symbol_asset['file']).read_text(encoding='utf-8'))
    symbol = sx.children(lib, 'symbol')[0]
    pins = {str(sx.child(pin, 'number')[1]): str(sx.child(pin, 'name')[1])
            for unit in sx.children(symbol, 'symbol') for pin in sx.children(unit, 'pin')}
    assert pins == {'1': 'K1', '2': 'A', '3': 'K2', '4': 'K3', '5': 'K4'}
    assert sx.property_value(symbol, 'Datasheet') == part['kicad_symbol_metadata']['Datasheet']
    assert sx.property_value(symbol, 'Description') == part['kicad_symbol_metadata']['Description']
    assert library_current(part, directory, masters=masters, candidates={})
    changed = copy.deepcopy(part)
    changed['kicad_symbol_metadata']['Datasheet'] = 'https://example.test/new.pdf'
    assert not library_current(changed, directory, masters=masters, candidates={})
