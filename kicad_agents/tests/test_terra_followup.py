"""Check generated assets against the drawings cited in MAKE_ALL_TERRA_CAD_EVIDENCE."""
import pytest
import yaml

import working_oomp_populate_diode_extra
import working_oomp_populate_connector_extra
import working_oomp_populate_kicad
import zcode_part_details as intake
from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_library_agent import Masters, build_part, library_current


def generate(folder, part):
    try:
        masters = Masters()
    except FileNotFoundError as error:
        pytest.skip(str(error))
    folder.mkdir()
    part['md5_6_alpha'] = 'abc123'
    (folder / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
    report = build_part(folder, masters=masters, candidates={})
    assert report['status'] == 'complete'
    assert library_current(part, folder, masters=masters, candidates={})
    assets = {a['kind']: sx.parse((folder / 'data/kicad' / a['file']).read_text(encoding='utf-8'))
              for a in report['assets']}
    symbol = sx.children(assets['symbol'], 'symbol')[0]
    pins = {sx.value(p, 'number'): (sx.value(p, 'name'), p[1])
            for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')}
    return pins, assets


def pads(assets, variant='machine_solder'):
    return sorted((p[1], *map(float, sx.child(p, 'at')[1:3]), *map(float, sx.child(p, 'size')[1:3]))
                  for p in sx.children(assets[variant], 'pad'))


@pytest.mark.parametrize('cap,offset,width,height', [(100, 1.4, 1.4, 2.8), (10, 1.475, 1.15, 2.7)])
def test_1210_separate_hand_and_reflow(tmp_path, cap, offset, width, height):
    name = f'electronic_capacitor_1210_{cap}_micro_farad'
    part = intake.read_definition(intake.ROOT / intake.SOURCE / name / 'working.yaml')
    _, assets = generate(tmp_path / name, part)
    assert pads(assets) == [('1', -offset, 0, width, height), ('2', offset, 0, width, height)]
    assert pads(assets, 'hand_solder') == [('1', -1.5625, 0, 1.325, 2.7), ('2', 1.5625, 0, 1.325, 2.7)]


def test_ec15_top_view_and_no_plcc_model(tmp_path):
    name = 'electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15'
    path = intake.ROOT / intake.SOURCE / name / 'working.yaml'
    part = intake.read_definition(path)
    pins, assets = generate(tmp_path / name, part)
    assert pins == {'1': ('DIN', 'input'), '2': ('VDD', 'power_in'),
                    '3': ('DOUT', 'output'), '4': ('VSS', 'power_in')}
    assert pads(assets) == [('1', -.475, .475, .55, .55), ('2', .475, .475, .55, .55),
                            ('3', .475, -.475, .55, .55), ('4', -.475, -.475, .55, .55)]
    assert not sx.children(assets['machine_solder'], 'model')
    assert '3484_Datasheet' not in sx.dumps(assets['symbol'])
    invalid = yaml.safe_load(path.read_text(encoding='utf-8'))
    invalid.pop('kicad_pin_remap')
    candidate = tmp_path / name / 'working.yaml'
    candidate.write_text(yaml.safe_dump(invalid), encoding='utf-8')
    with pytest.raises(ValueError, match='land pattern'):
        intake.read_definition(candidate)


def test_apa102_lens_view_rotated_180(tmp_path):
    name = 'electronic_led_2020_rgb_apa102_led_color_apa102_2020'
    part = intake.read_definition(intake.ROOT / intake.SOURCE / name / 'working.yaml')
    pins, assets = generate(tmp_path / name, part)
    assert pins == {'1': ('VDD', 'power_in'), '2': ('CKO', 'output'), '3': ('SDO', 'output'),
                    '4': ('SDI', 'input'), '5': ('CKI', 'input'), '6': ('GND', 'power_in')}
    assert sorted((-x, -y, pins[n][0]) for n, x, y, *_ in pads(assets)) == [
        (-.85, -.9, 'SDI'), (-.85, 0, 'CKI'), (-.85, .9, 'GND'),
        (0, -.59, 'GND'), (0, .83, 'VDD'),
        (.85, -.9, 'SDO'), (.85, 0, 'CKO'), (.85, .9, 'VDD')]


def test_pesd_ug_common_anode_and_orientation(tmp_path):
    name = 'electronic_diode_esd_array_sot_353_nexperia_pesd3v3l4ug'
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'diode',
            'taxonomy_14': 'nexperia', 'taxonomy_15': 'pesd3v3l4ug'}
    working_oomp_populate_kicad.add_kicad_details(part)
    assert part['kicad_review_blocked']
    working_oomp_populate_diode_extra.main(extras_dict={name: part})
    working_oomp_populate_kicad.add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
    pins, assets = generate(tmp_path / name, part)
    assert pins == {str(i): (pin, 'passive') for i, pin in enumerate(['K1', 'A', 'K2', 'K3', 'K4'], 1)}
    assert [(n, x, y) for n, x, y, *_ in pads(assets)] == [
        ('1', -.8375, -.65), ('2', -.8375, 0), ('3', -.8375, .65),
        ('4', .8375, .65), ('5', .8375, -.65)]


def test_te_side_entry_geometry_and_variants(tmp_path):
    name = 'electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_te_connectivity_1776275_2'
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'terminal_block',
            'taxonomy_4': '3_5_mm_pitch', 'taxonomy_5': 'through_hole', 'taxonomy_6': '2_pin',
            'kicad_review_blocked': 'previous vertical selection'}
    working_oomp_populate_connector_extra.main(extras_dict={name: part})
    working_oomp_populate_kicad.add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
    pins, assets = generate(tmp_path / name, part)
    assert set(pins) == {'1', '2'} and all(t == 'passive' for _, t in pins.values())
    assert pads(assets) == [('1', 0, 0, 2.4, 2.4), ('2', 3.5, 0, 2.4, 2.4)]
    fp = assets['machine_solder']
    assert fp == assets['hand_solder']
    assert not sx.children(fp, 'model')
    assert all(float(sx.value(p, 'drill')) == 1.2 for p in sx.children(fp, 'pad'))
    boxes = {sx.value(r, 'layer'): tuple(float(v) for k in ('start', 'end') for v in sx.child(r, k)[1:])
             for r in sx.children(fp, 'fp_rect')}
    assert boxes['F.Fab'] == (-1.75, -3.4, 5.25, 3.6)
    assert boxes['F.CrtYd'] == (-2.75, -3.9, 5.75, 4.1)


def test_kf235_lead_pairs_and_envelope(tmp_path):
    name = 'electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_kf235_5_0_2p'
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector', 'taxonomy_3': 'terminal_block',
            'taxonomy_4': '5_mm_pitch', 'taxonomy_5': 'through_hole', 'taxonomy_6': '2_pin',
            'taxonomy_15': 'kf235_5_0_2p', 'kicad_review_blocked': 'unverified'}
    working_oomp_populate_connector_extra.main(extras_dict={name: part})
    working_oomp_populate_kicad.add_kicad_details(part)
    folder = tmp_path / name
    pins, assets = generate(folder, part)
    assert set(pins) == {'1', '2'} and all(t == 'passive' for _, t in pins.values())
    assert pads(assets) == [('1', 2.5, -2.5, 2, 2), ('1', 2.5, 2.5, 2, 2),
                            ('2', -2.5, -2.5, 2, 2), ('2', -2.5, 2.5, 2, 2)]
    fp = assets['machine_solder']
    assert fp == assets['hand_solder']
    assert not sx.children(fp, 'model') and 'Phoenix' not in sx.dumps(fp)
    assert all(p[2:4] == ['thru_hole', 'circle'] and float(sx.value(p, 'drill')) == 1.2
               for p in sx.children(fp, 'pad'))
    boxes = {sx.value(r, 'layer'): tuple(float(v) for k in ('start', 'end') for v in sx.child(r, k)[1:])
             for r in sx.children(fp, 'fp_rect')}
    assert boxes['F.Fab'] == (-6, -5.55, 5.5, 7.15)
    assert boxes['F.CrtYd'] == (-6.5, -6.05, 6, 7.65)
    assert sorted((n, x - .25, .8 - y) for n, _, x, y, *_ in part['package_drawing']['pins']) == [
        (n, x, y) for n, x, y, *_ in pads(assets)]
    for invalid in [dict(part, kicad_land_pattern=''),
                    dict(part, kicad=dict(part['kicad'], hand_solder='wrong:master'))]:
        assert not library_current(invalid, folder, candidates={})
        (folder / 'working.yaml').write_text(yaml.safe_dump(invalid), encoding='utf-8')
        with pytest.raises(ValueError, match='four-hole'):
            build_part(folder, candidates={})


def test_skip_only_matching_unavailable_package_model(tmp_path):
    from kicad_agents.kicad_render_action import unavailable_intake_models
    report = tmp_path / 'data/intake_assets.yaml'
    report.parent.mkdir()
    assert unavailable_intake_models(tmp_path) == set()
    intake_report = dict(part_id=tmp_path.name, model_status='unavailable',
                         models=[dict(reference='missing.step'),
                                 dict(reference='local.step', file='verified.step')])
    report.write_text(yaml.safe_dump(intake_report), encoding='utf-8')
    assert unavailable_intake_models(tmp_path) == {'missing.step'}
    for change in (dict(part_id='another_part'), dict(model_status='available')):
        report.write_text(yaml.safe_dump({**intake_report, **change}), encoding='utf-8')
        assert unavailable_intake_models(tmp_path) == set()
