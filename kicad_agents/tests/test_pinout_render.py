"""Pinout projections, scheduling, publication and bundle integrity."""
import hashlib
import json
from pathlib import Path
import shutil
from unittest.mock import patch

from PIL import Image
import pytest

from kicad_agents import mat_render_action as mat, pinout_render_action as action
from kicad_agents import pinout_sheet, readme_action, render_missing
from kicad_agents.part_file_table import file_table
from working_action import defer_render_action
from working_oomp import add_part_build_actions

TIMER = 'electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr'
MCU = 'electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au'
SMALL = 'electronic_led_0201_green_tint'
RADIAL = 'electronic_led_3_mm_red_tint'
RESISTOR = 'electronic_resistor_0805_10000_ohm'
HEADER = 'electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_20_pin'


def plan(key):
    part = action.ROOT/'parts'/key
    return pinout_sheet.layout(part, json.loads((part/'data/display_render/manifest.json').read_bytes()))


def test_projection_names_and_scale(tmp_path):
    tiny, resistor, radial, timer, mcu = map(plan, [SMALL, RESISTOR, RADIAL, TIMER, MCU])
    assert tiny['orientation'] == 'bottom'
    assert radial['orientation'] == 'side'
    for led in (tiny, radial):
        assert [(p['number'],p['name'],p['side']) for p in led['pins']] == [
            ('1','Cathode','L'), ('2','Anode','R')]
    for view in (tiny, resistor, radial, timer, mcu):
        assert view['reference'] == 'Rice grain'
        assert view['reference_mm'] == 5
        assert view['center_mm'][1] > view['reference_center_mm'][1]
    assert resistor['title'] == '10 kΩ resistor'
    assert timer['reference'] == 'Rice grain'
    assert timer['identifiers']['md5_6_alpha'] == '8zvwwd'
    assert mcu['identifiers']['md5_6_alpha'] == '2llncw'
    for view in (tiny, resistor, radial, timer, mcu):
        ids = view['identifiers']
        assert set(ids) == {'md5_6_alpha', 'bip_39_4_word_space'}
        assert len(ids['md5_6_alpha']) == 6
        assert len(ids['bip_39_4_word_space'].split()) == 4
    assert pinout_sheet.reference(14.99) == ('Rice grain', 5)
    assert pinout_sheet.reference(15) == ('AA battery', 50.5)
    assert [p['name'] for p in timer['pins']] == [
        'GND', 'TRIG', 'OUT', '/RST', 'CONT', 'THRES', 'DISCH', 'VCC']
    assert ''.join(p['side'] for p in mcu['pins']) == 'L'*8+'B'*8+'R'*8+'T'*8
    assert mcu['pins'][28]['name'] == '/RESET/PC6'
    assert tiny['sheet_mm'][0] < resistor['sheet_mm'][0] < timer['sheet_mm'][0] < mcu['sheet_mm'][0]
    for view in (tiny, resistor, radial, timer, mcu):
        assert view['reference_center_mm'][1] == pytest.approx(-view['sheet_mm'][1]/2)
        path = tmp_path/'paper.png'
        pinout_sheet.print_sheet(view, path)
        with Image.open(path) as image:
            assert image.size == (4000, view['print_height'])


def test_legacy_code_on_render_worker(tmp_path):
    # Five hex-compatible characters need a non-hex final character to
    # distinguish an alpha link from an old six-digit hexadecimal link.
    meta = tmp_path/'working.yaml'
    code = '123ab'
    digest = f'{int(code,36):06x}' + '0'*26
    meta.write_text(f'md5: {digest}\nmd5_6_alpha: {code}\nbip_39_4_word_space: one two three four\n')
    assert pinout_sheet.identifiers(tmp_path)['md5_6_alpha'] == '123abg'
    meta.write_text(meta.read_text().replace(code, 'abcde'))
    with pytest.raises(pinout_sheet.UnsupportedLayout, match='identifiers'):
        pinout_sheet.identifiers(tmp_path)


def test_header_flip_and_work_surface(tmp_path):
    header = plan(HEADER)
    assert header['orientation'] == 'header'
    assert header['reference'] == 'AA battery'
    assert header['reference_mm'] == 50.5
    assert header['reference_center_mm'][1] == pytest.approx(-header['sheet_mm'][1]/2)
    assert header['identifiers'] == dict(md5_6_alpha='6ci9ev',
                                         bip_39_4_word_space='pencil high pave sun')
    assert header['package_mm'] == pytest.approx([50.8, 10.36])
    pins = header['pins']
    assert [p['name'] for p in pins] == [f'Pin_{n}' for n in range(1,21)]
    assert all(p['side'] == 'B' for p in pins)
    assert [p['x'] for p in pins] == pytest.approx([(n-9.5)*2.54 for n in range(20)])
    pinout_sheet.print_sheet(header, tmp_path/'paper.png')
    with Image.open(tmp_path/'paper.png') as page:
        # Measure the solid symbol and apertures in the print, before camera tilt.
        logo = page.crop((130,190,620,520))
        ink = logo.getchannel('R').point(lambda p: 255 if p < 40 else 0)
        mark = ink.crop(ink.getbbox())
        assert mark.size == (420,240)
        assert [x for x in range(420) if not mark.getpixel((x,120))] == [
            *range(60,180), *range(240,360)]
        for x in (120,300):
            assert [y for y in range(240) if not mark.getpixel((x,y))] == list(range(60,180))
    assert not (tmp_path/'base.png').exists()
    assert header['tilt'] > plan(MCU)['tilt'] > .32


def test_scheduled_after_library_and_deferred(monkeypatch):
    part = {'name': TIMER, 'display_render': {'image': 'data/display_render/render.png'}}
    add_part_build_actions(part, 0)
    jobs = [a for key,mode in part.items() if key.startswith('oomlout_') for a in mode['actions']]
    scripts = [Path(a.get('file_python','')).name for a in jobs]
    pos = scripts.index('pinout_render_action.py')
    assert pos > scripts.index('kicad_library_agent.py')
    monkeypatch.setenv('_OOMP_DEFER_3D','1')
    assert defer_render_action(jobs[pos])


def test_scene_and_kicad_changes_invalidate_staged_pinout(tmp_path):
    part = action.ROOT/'parts'/TIMER
    staged = tmp_path/TIMER/'data/display_render'
    shutil.copytree(part/'data/display_render', staged)
    assert action.current(staged)
    studio = json.loads((staged/'manifest.json').read_bytes())
    assert render_missing.complete(staged, TIMER, studio['recipe'])
    manifest = staged/'manifest.json'
    original = manifest.read_bytes()
    for eol in (b'\n', b'\r\n'):
        manifest.write_bytes(original.replace(b'\r\n',b'\n').replace(b'\n',eol))
        assert mat.current(staged)
        assert action.current(staged)
        assert render_missing.complete(staged, TIMER, studio['recipe'])
    manifest.write_bytes(original + b' ')
    assert not action.current(staged)
    assert not mat.current(staged)
    manifest.write_bytes(original)
    with patch.object(action.subprocess, 'run') as run:
        assert action.build(staged.parents[1])
        run.assert_not_called()
    for src in pinout_sheet.sources(part):
        dest = staged.parents[1]/src.relative_to(part)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
    assert action.current(staged)
    metadata = staged.parents[1]/'working.yaml'
    metadata.write_bytes((part/'working.yaml').read_bytes()+b'\nunrelated: value\n')
    assert action.current(staged)
    metadata.write_bytes(metadata.read_bytes().replace(b'md5_6_alpha: 8zvww', b'md5_6_alpha: 8zvwwx'))
    assert not action.current(staged)
    metadata.unlink()
    dest.write_bytes(b'different footprint')
    assert not action.current(staged)
    shutil.copyfile(src, dest)
    assert action.current(staged)
    (staged/'pinout.blend').unlink()
    assert not render_missing.complete(staged, TIMER, studio['recipe'])
    for name in action.ARTIFACTS:
        (staged/name).unlink(missing_ok=True)
    assert not action.complete(staged, studio['recipe'])


def test_queue_install_requires_all_four_extra_files(tmp_path):
    staged = tmp_path/'stage'/TIMER/'data/display_render'
    destination = tmp_path/'queue'/TIMER/'data/display_render'
    source = action.ROOT/'parts'/TIMER/'data/display_render'
    shutil.copytree(source, staged)
    (staged/'pinout.blend').unlink()
    with pytest.raises(ValueError, match='Unexpected staging'):
        render_missing.install(staged, destination, tmp_path/'previous')
    assert not destination.exists()
    shutil.copyfile(source/'pinout.blend', staged/'pinout.blend')
    render_missing.install(staged, destination, tmp_path/'previous')
    assert action.current(destination)


def test_backfill_published_pair_outside_added_list(tmp_path, monkeypatch):
    monkeypatch.setattr(render_missing, 'WORK', tmp_path/'external')
    src = action.ROOT/'parts'/HEADER
    published = tmp_path/'parts'/HEADER
    folder = published/render_missing.DISPLAY
    folder.mkdir(parents=True)
    original = src/render_missing.DISPLAY
    for name in render_missing.ARTIFACTS:
        shutil.copy2(original/name, folder/name)
    for p in [*pinout_sheet.sources(src), src/'working.yaml']:
        destination = published/p.relative_to(src)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, destination)
    recipe = action.check_studio(folder)['recipe']
    recipes = {HEADER: recipe}
    evidence = Path(recipe['marking']['evidence']['file'])
    (tmp_path/evidence).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path/evidence).write_bytes((action.ROOT/evidence).read_bytes().replace(b'\r\n', b'\n'))
    index = tmp_path/render_missing.RECIPES
    index.parent.mkdir(parents=True)
    index.write_text(json.dumps(recipes))
    assert render_missing.discover(tmp_path, recipes)['pinout'] == [HEADER]
    monkeypatch.setattr(render_missing, 'ROOT', tmp_path)
    monkeypatch.setattr(render_missing, 'check_inputs', lambda *_: None)
    monkeypatch.setenv('OOMP_RENDER_BACKEND', 'scalar')

    def render(command, **kwargs):
        assert command[-1] == '--pinout-only'
        assert kwargs['env']['OOMP_RENDER_BACKEND'] == 'auto_cuda'
        for name in action.ARTIFACTS:
            shutil.copy2(original/name, Path(command[-2])/name)

    with patch.object(render_missing.subprocess, 'run', side_effect=render) as run:
        assert render_missing.process(tmp_path, HEADER, recipe, False, None) == 'rendered'
        assert render_missing.process(tmp_path, HEADER, recipe, False, None) == 'skipped'
        run.assert_called_once()
    assert set(p.name for p in folder.iterdir()) == set(render_missing.ARTIFACTS + action.ARTIFACTS)
    assert render_missing.discover(tmp_path, recipes)['published'] == [HEADER]
    assert not render_missing.staged(HEADER).exists()


def test_unavailable_projection_never_guesses():
    with pytest.raises(pinout_sheet.UnsupportedLayout):
        pinout_sheet.layout(Path('unknown'), {'recipe':{'family':'ic','package':'bga_144'}})


def test_unsupported_packaging_and_missing_cad_leave_mat_and_studio(tmp_path):
    staged = tmp_path/'test_unknown'/'data/display_render'
    staged.mkdir(parents=True)
    for recipe in ({'package': 'bga_144', 'family': 'ic'},
                   {'package': 'soic_8', 'family': 'integrated_circuit'}):
        (staged/'manifest.json').write_text(json.dumps({'recipe':recipe}))
        assert action.complete(staged, recipe)


def test_projection_rejects_transforms_and_pin_mismatches():
    symbol = pinout_sheet.sx.parse(
        '(kicad_symbol_lib (symbol "LED" (symbol "unit" '
        '(pin (name "K") (number "1")) (pin (name "A") (number "2")))))')
    recipe = {'family':'led', 'model':{'relative_path':'LED.step'}}
    for offset, number in [(1, 2), (0, 3)]:
        footprint = pinout_sheet.sx.parse(
            f'(footprint "LED" (model "lib/LED.step" (offset (xyz {offset} 0 0)))'
            f'(pad "1" smd rect (at -1 0)) (pad "{number}" smd rect (at 1 0)))')
        with pytest.raises(pinout_sheet.UnsupportedLayout, match='transformed|one numbered pad'):
            pinout_sheet.pin_rows(symbol, footprint, recipe)


def test_web_primary_order_and_fallback():
    from kicad_agents.web_manifest_action import _load_config, _primary_assets
    config = _load_config(None)
    views = ['data/display_render/' + name for name in ('pinout_preview.webp', 'mat_preview.webp', 'preview.webp')]
    for i in range(len(views)):
        files = [{'path': name} for name in ['data/intake_render/mat_preview.webp', *reversed(views[i:])]]
        selected = [item['path'] for item in _primary_assets(files, config)]
        assert selected[:len(views)-i] == views[i:]


def test_readme_and_file_table():
    part = {'name_short': 'Part', 'part_page': {'main_image': {}, 'diagrams': []},
            'display_render': {'image': 'data/display_render/render.png'}, 'model_3d': {},
            'mat_render_file':'data/display_render/mat.png', 'pinout_render_file':'data/display_render/pinout.png'}
    for name in (readme_action.HEADER_TEMPLATE, readme_action.COMPONENT_TEMPLATE):
        content = readme_action._template(name).render(p=part)
        assert content.index('pinout.png') < content.index('mat.png') < content.index('render.png')
        assert 'pinout.blend' in content
        fallback = readme_action._template(name).render(p=dict(part, pinout_render_file=''))
        assert 'pinout.png' not in fallback and fallback.index('mat.png') < fallback.index('render.png')
    table = file_table({'data/display_render/'+n for n in (*action.ARTIFACTS, *render_missing.ARTIFACTS)})
    assert table.index('pinout.png') < table.index('mat.png') < table.index('render.png')
    row = next(line for line in table.splitlines() if 'pinout_preview.webp' in line)
    assert 'pinout.blend' in row and 'pinout.png' in row


def test_mat_checkout_endings_do_not_mask_code_changes(tmp_path, monkeypatch):
    script = tmp_path/'mat_blender.py'
    script.write_bytes(b'# original\n')
    monkeypatch.setattr(mat, 'BLENDER_SCRIPT', script)
    (tmp_path/'manifest.json').write_text(json.dumps({'recipe':{}, 'model':{'actual_bounds_mm':[3,3,3]}}))
    record = mat.inputs(tmp_path)
    record[script.name] = hashlib.sha256(b'# original\r\n').hexdigest()
    record['mat_render_action.py'] = mat.PREVIOUS_EOL_ACTION
    for name in mat.OUTPUTS:
        (tmp_path/name).write_bytes(b'test')
    (tmp_path/'mat_manifest.json').write_text(json.dumps(
        {'inputs':record,'artifacts':{name:mat.digest(tmp_path/name) for name in mat.OUTPUTS}}))
    assert mat.current(tmp_path)
    script.write_bytes(b'# changed\n')
    assert not mat.current(tmp_path)
