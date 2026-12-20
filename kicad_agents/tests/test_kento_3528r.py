"""Exercise the actual LED definition, KiCad symbol and both assembly variants."""
import json

import pytest
import yaml

import working_oomp_populate_led_extra as led
from kicad_agents import kicad_library_agent as lib, kicad_sexpr as sx


@pytest.fixture(scope='module')
def masters():
    try:
        return lib.Masters()
    except FileNotFoundError as error:
        pytest.skip(str(error))


def test_kento_review_matches_promoted_selection():
    agent = lib.ROOT / 'kicad_agents'
    record = yaml.safe_load((agent / 'component_records/JLC_C2305.yaml').read_text(encoding='utf-8'))
    choices = json.loads((agent / 'jlc_house_parts/reviewed_choices.json').read_bytes())
    choice, = [row for row in choices if row['code'] == 'C2305']
    assert choice['part_id'] == record['part_id'] == lib.KENTO_ID
    for key in ('datasheet_pages', 'visual_review'):
        assert choice['selection'][key] == record['jlc_selection'][key]


@pytest.mark.parametrize('symbol', [None, 'Device:LED'])
def test_null_led_selections_are_reviewable(tmp_path, symbol, masters):
    folder = tmp_path / 'electronic_led_unverified'
    folder.mkdir()
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'led', 'md5_6_alpha': 'ABC123',
            'kicad': {'symbol': symbol, 'machine_solder': None, 'hand_solder': None,
                      'allow_project_fallback': False}}
    (folder / 'working.yaml').write_text(yaml.safe_dump(part))
    result = lib.build_part(folder, masters, {})
    assert result['status'] == 'needs_review'
    assert [a['kind'] for a in result['assets']] == (['symbol'] if symbol else [])
    assert any('machine_solder' in issue for issue in result['issues'])


def test_kento_3528r_drawing_and_cache(tmp_path, masters):
    folder = tmp_path / lib.KENTO_ID
    out = folder / 'data/kicad'
    out.mkdir(parents=True)
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'led', 'taxonomy_3': '3528',
            'md5_6_alpha': 'ABC123', 'part_number_manufacturer': '3528R'}
    led.main(extras_dict={folder.name: part})
    (folder / 'working.yaml').write_text(yaml.safe_dump(part))
    stale = ['kicad_footprint_machine_solder' + ext for ext in ('.step', '_3d.png')]
    for filename in stale:
        (out / filename).write_bytes(b'old 0805')
    result = lib.build_part(folder, masters, {})
    assert result['status'] == 'complete'
    assert lib.library_current(part, folder, masters, {})
    for filename in stale:
        assert not (out / filename).exists()
        assert next((out / 'previous_generated').rglob(filename)).read_bytes() == b'old 0805'
    assets = {a['kind']: sx.parse((out / a['file']).read_text(encoding='utf-8')) for a in result['assets']}
    symbol = sx.child(assets['symbol'], 'symbol')
    assert {sx.value(pin, 'number'): sx.value(pin, 'name') for unit in sx.children(symbol, 'symbol')
            for pin in sx.children(unit, 'pin')} == {'1': 'A', '2': 'K'}
    for variant in ('machine_solder', 'hand_solder'):
        footprint = assets[variant]
        assert not sx.children(footprint, 'model')
        pads = sx.children(footprint, 'pad')
        assert len(pads) == 2
        assert {pad[1]: sx.child(pad, 'at')[1:] for pad in pads} == {'1': ['-1.45', '0'], '2': ['1.45', '0']}
        for pad in pads:
            assert sx.child(pad, 'size')[1:] == ['1.4', '2.6']
            assert sx.child(pad, 'layers')[1:] == ['F.Cu', 'F.Paste', 'F.Mask']
        assert any(sx.value(line, 'layer') == 'F.SilkS' and
                   sx.child(line, 'start')[1] == sx.child(line, 'end')[1] == '2.45'
                   for line in sx.children(footprint, 'fp_line'))
    del part['kicad_pin_remap']
    assert not lib.library_current(part, folder, masters, {})
    (folder / 'working.yaml').write_text(yaml.safe_dump(part))
    with pytest.raises(ValueError, match='anode 1, cathode 2'):
        lib.build_part(folder, masters, {})
