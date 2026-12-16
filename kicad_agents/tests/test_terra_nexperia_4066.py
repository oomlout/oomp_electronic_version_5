"""Validate the SOT762-1 switch and optional exposed land, datasheet figs. 6/21."""
import copy
from pathlib import Path

import pytest
import yaml

import working_oomp_populate_ic_extra
from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_library_agent import Masters, build_part, library_current

PART = 'electronic_ic_logic_analog_switch_qfn_14_nexperia_74hc4066bq'
VARIANT = 'nexperia_74hc4066bq_optional_exposed_land'


def test_4066_full_population_preserves_verified_geometry():
    import working_oomp_populate
    import working_oomp_populate_extra_detail
    part = next(row for row in working_oomp_populate.legacy_options(exact_part_id=PART)
                if working_oomp_populate.build_oomp_id(row) == PART)
    working_oomp_populate_extra_detail.main(extras=[part])
    assert part['dimensions_mm'] == {'length': 3.0, 'width': 2.5, 'height': 0.85}
    assert part['package_drawing']['body'] == [2.5, 3.0]
    assert part['pins']['pin_1']['name'] == '1Y'
    sides = [row[1] for row in part['package_drawing']['pins']]
    assert [sides.count(side) for side in ('top', 'left', 'bottom', 'right')] == [2, 5, 2, 5]


def test_4066_switch_and_optional_land(tmp_path):
    try:
        masters = Masters()
    except FileNotFoundError as error:
        pytest.skip(str(error))
    root = Path(__file__).resolve().parents[2]
    part = yaml.safe_load((root / 'parts' / PART / 'working.yaml').read_text(encoding='utf-8'))
    working_oomp_populate_ic_extra.main(extras_dict={PART: part})
    assert part['dimensions_mm'] == {'length': 3.0, 'width': 2.5, 'height': 0.85}
    assert len(part['package_drawing']['pins']) == 14
    folder = tmp_path / PART
    folder.mkdir()
    (folder / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    manifest = build_part(folder, masters=masters, candidates={})
    assert manifest['status'] == 'complete'
    asset = next(a for a in manifest['assets'] if a['kind'] == 'symbol')
    assert asset['symbol_variant'] == VARIANT
    symbol = sx.children(sx.parse((folder / 'data/kicad' / asset['file']).read_text(encoding='utf-8')), 'symbol')[0]
    assert sx.property_value(symbol, 'Datasheet') == part['datasheet_url']
    assert sx.property_value(symbol, 'Description') == part['kicad_symbol_metadata']['Description']
    units = [{(str(sx.child(pin, 'number')[1]), str(pin[1])) for pin in sx.children(unit, 'pin')}
             for unit in sx.children(symbol, 'symbol')]
    assert [unit for unit in units if unit] == [
        {('1', 'bidirectional'), ('2', 'bidirectional'), ('13', 'input')},
        {('3', 'bidirectional'), ('4', 'bidirectional'), ('5', 'input')},
        {('8', 'bidirectional'), ('9', 'bidirectional'), ('6', 'input')},
        {('10', 'bidirectional'), ('11', 'bidirectional'), ('12', 'input')},
        {('7', 'power_in'), ('14', 'power_in'), ('15', 'passive')},
    ]
    footprint_asset = next(a for a in manifest['assets'] if a['kind'] == 'machine_solder')
    footprint = sx.parse((folder / 'data/kicad' / footprint_asset['file']).read_text(encoding='utf-8'))
    pads = {str(p[1]): (float(sx.child(p, 'at')[1]), float(sx.child(p, 'at')[2]))
            for p in sx.children(footprint, 'pad') if str(p[1])}
    assert set(pads) == {str(i) for i in range(1, 16)}
    assert pads['15'] == (0, 0)
    assert pads['1'][1] < 0 and pads['14'][1] < 0 and pads['1'][0] < pads['14'][0]
    assert pads['2'][0] < 0 < pads['13'][0] and pads['7'][1] > 0 and pads['8'][1] > 0
    assert abs(pads['3'][1] - pads['2'][1]) == pytest.approx(0.5)
    assert library_current(part, folder, masters=masters, candidates={})
    changed = copy.deepcopy(part)
    changed.pop('kicad_symbol_variant')
    assert not library_current(changed, folder, masters=masters, candidates={})
