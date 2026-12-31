"""Build or reuse the companion measuring-mat view for one reviewed studio render."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ''):
    sys.path.insert(0, str(ROOT))

from kicad_agents.intake_render import blender_path, cad_python

SCENE = ROOT / 'source_file/display_render/examples/oobb_mat_study/oobb_mat_study.blend'
BLENDER_SCRIPT = Path(__file__).with_name('mat_blender.py')
LARGE_BLENDER_SCRIPT = Path(__file__).with_name('mat_blender_large.py')
JST_PH_BLENDER_SCRIPT = Path(__file__).with_name('mat_blender_jst_ph.py')
WIDE_CONNECTOR_BLENDER_SCRIPT = Path(__file__).with_name('mat_blender_wide_connector.py')
PACKAGE_SCRIPT = Path(__file__).with_name('mat_package.py')
OUTPUTS = ('mat.png', 'mat_preview.webp')
# Device selection leaves the scene, framing and material inputs unchanged.
PREVIOUS_DEVICE_ACTION = '00f9228f4140595affbef6dd3e09d2b225c99bf6cb5e36b58fffc744e97046f4'
# Before accepting mat_blender.py with either checkout line ending.
PREVIOUS_EOL_ACTION = '16c67348fdd32ea79e07db7b9d2cf3ca00bd579f5c40aee753cfffc9f4edb096'
PREVIOUS_ACTION = 'cca7b88b3832fd13bc55fd6885ba7a5f6d42b99ecafee41122520bb924880922'
PREVIOUS_SELECTION_ACTION = 'f763f166578f867030e76c2e3276e11b7741f7c9a6be128cb0116599ecc769b8'
PREVIOUS_CLEARANCE_ACTION = 'db5d0e8929249a261b8bc8d6a79e9c21beeba8635387dc895c8ae9374bc49e67'
PREVIOUS_FRAMING_ACTION = 'ae3bb87a090ae5d1c50526b8002ec496a3b56e66b446ab05621fcf18fbe3f5d3'
PREVIOUS_JST_FRAMING_ACTION = '5d436d4a0195e5a25fd2a80d4b53146e6bb230c51f2fdfcc5da1c8dcdeea9d60'
PREVIOUS_PACKAGE_ACTION = '5f1eefed802f8ad00b43af5467d5c708c0caa4206e9bcd396573557a99a5b215'
PREVIOUS_PACKAGE_SCRIPT = 'b4f2d08539794253577ec9d4fb930ff12eab328263213b07a348e4f3c855ba9c'
PREVIOUS_4UCON_PACKAGE_ACTION = '0e30d189ebaef5f095e14ee48b40b6a99d10ff1c01c47a92bb9cc9efa22f2f43'
PREVIOUS_4UCON_PACKAGE_SCRIPT = '3dd371faedc2ad74d08bb025253789ab82cf74926f211e8cf6e74db55b730def'
PREVIOUS_WIDE_CONNECTOR_ACTION = '176dcb579c5ae956436803c1bd09b22d84991abd60e9d36fad35c6338d47269e'
PREVIOUS_IDC_ACTION = 'a840f1c8fab6aa6af2334e8ed00bc22c5453075f5855844d2d33375524b62888'
PREVIOUS_IDC_PACKAGE_SCRIPT = 'a3bba5b7d4674526d441d8d19d70282ed1bc8c79f15396d656f341d8a5f0e2d5'
# The archive loader fix changes no geometry for already-rendered packages.
PREVIOUS_ARCHIVE_ACTION = '47a9869b019a3940d846c175f5610975d00012e16ae8e6e4efdf0b2ea0f8eca6'
PREVIOUS_ARCHIVE_PACKAGE_SCRIPT = '60f4a7536228c671d680377f35e7d595970c8697b47f07fe7c293d5bf1365fc2'
# Texture hooks are opt-in through a pinned adapter.  The old package worker
# produced identical output for manifests without an adapter.
PREVIOUS_TEXTURE_HOOK_ACTION = '04e46cfa89a0217210cb631d649d784787f5301153e53f1dc21c10bd94d43859'
PREVIOUS_TEXTURE_HOOK_PACKAGE = '40df3237f2ed36dea9bd3b6893647aa1fec4bb6c5b9289947872b9f481d90b13'
JST_PH_SIDE_MODEL = 'kicad_agents/display_model_jst_ph_sm4_side.py'
TERMINAL_4UCON_MODEL = 'kicad_agents/display_model_4ucon_1406.py'
IDC_BOX_HEADER_MODEL = 'kicad_agents/display_model_idc_box_header.py'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def matches_text_hash(path, recorded):
    """Compare the live text with manifests from LF and CRLF checkouts."""
    content = path.read_bytes().replace(b'\r\n', b'\n')
    return any(hashlib.sha256(data).hexdigest() == recorded
               for data in (content, content.replace(b'\n', b'\r\n')))


def footprint_extent(folder):
    manifest = json.loads((folder / 'manifest.json').read_bytes())
    bounds = manifest['model']['actual_bounds_mm']
    recipe = manifest['recipe']
    on_side = recipe.get('family') == 'led' and recipe.get('package', '').startswith('radial_')
    footprint = (bounds[0], bounds[2] if on_side else bounds[1])
    return max(footprint)


def needs_large_mat(folder):
    # Leave extra clearance for raised connector housings at the grid edge.
    # A long, thin diode lead does not have the same projected silhouette.
    recipe = json.loads((folder / 'manifest.json').read_bytes())['recipe']
    limit = 58 if recipe.get('family') == 'connector' else 60
    return footprint_extent(folder) > limit


def renderer_for(folder):
    if needs_large_mat(folder):
        return LARGE_BLENDER_SCRIPT
    recipe = json.loads((folder / 'manifest.json').read_bytes())['recipe']
    model = recipe.get('model', {}).get('relative_path')
    extent = footprint_extent(folder)
    if model == 'kicad_agents/display_model_jst_ph_sm4_top.py' and extent > 20:
        return JST_PH_BLENDER_SCRIPT
    if (model == IDC_BOX_HEADER_MODEL or (model == JST_PH_SIDE_MODEL and extent > 20)
            or (model == TERMINAL_4UCON_MODEL and extent > 24)):
        return WIDE_CONNECTOR_BLENDER_SCRIPT
    return BLENDER_SCRIPT


def inputs(folder):
    paths = [folder / 'manifest.json', SCENE, BLENDER_SCRIPT, PACKAGE_SCRIPT, Path(__file__)]
    renderer = renderer_for(folder)
    if renderer != BLENDER_SCRIPT:
        paths.append(renderer)
    return {p.name: digest(p) for p in paths}


def current(folder):
    path = folder / 'mat_manifest.json'
    if not path.is_file():
        return False
    try:
        manifest = json.loads(path.read_bytes())
        expected = inputs(folder)
        recorded = manifest['inputs']
        if not isinstance(recorded, dict):
            return False
        if recorded.get('mat_render_action.py') in (PREVIOUS_EOL_ACTION, PREVIOUS_DEVICE_ACTION):
            expected['mat_render_action.py'] = recorded['mat_render_action.py']
        for source in (BLENDER_SCRIPT, folder / 'manifest.json'):
            old = recorded.get(source.name)
            if old != expected[source.name] and matches_text_hash(source, old):
                expected[source.name] = old
        if recorded != expected:
            studio = json.loads((folder / 'manifest.json').read_bytes())
            if (not studio.get('model', {}).get('adapter_sha256') and
                    recorded.get(PACKAGE_SCRIPT.name) == PREVIOUS_TEXTURE_HOOK_PACKAGE):
                expected[PACKAGE_SCRIPT.name] = PREVIOUS_TEXTURE_HOOK_PACKAGE
            unchanged_texture_hook = dict(expected)
            unchanged_texture_hook['mat_render_action.py'] = PREVIOUS_TEXTURE_HOOK_ACTION
            if recorded.get('mat_render_action.py') == PREVIOUS_ARCHIVE_ACTION:
                expected['mat_render_action.py'] = PREVIOUS_ARCHIVE_ACTION
                if recorded.get(PACKAGE_SCRIPT.name) == PREVIOUS_ARCHIVE_PACKAGE_SCRIPT:
                    expected[PACKAGE_SCRIPT.name] = PREVIOUS_ARCHIVE_PACKAGE_SCRIPT
            recipe = studio['recipe']
            model = recipe.get('model', {}).get('relative_path')
            if model != IDC_BOX_HEADER_MODEL and recorded.get(PACKAGE_SCRIPT.name) == PREVIOUS_IDC_PACKAGE_SCRIPT:
                expected[PACKAGE_SCRIPT.name] = PREVIOUS_IDC_PACKAGE_SCRIPT
            unchanged_idc = dict(expected)
            unchanged_idc['mat_render_action.py'] = PREVIOUS_IDC_ACTION
            unchanged_wide = dict(expected)
            unchanged_wide['mat_render_action.py'] = PREVIOUS_WIDE_CONNECTOR_ACTION
            unchanged_4ucon = dict(expected)
            unchanged_4ucon['mat_render_action.py'] = PREVIOUS_4UCON_PACKAGE_ACTION
            unchanged_4ucon[PACKAGE_SCRIPT.name] = PREVIOUS_4UCON_PACKAGE_SCRIPT
            # The package change only adds support for the side-entry geometry.
            if (model not in (JST_PH_SIDE_MODEL, TERMINAL_4UCON_MODEL)
                    and recorded.get(PACKAGE_SCRIPT.name) == PREVIOUS_PACKAGE_SCRIPT
                    and recorded.get('mat_render_action.py') != expected['mat_render_action.py']):
                expected[PACKAGE_SCRIPT.name] = PREVIOUS_PACKAGE_SCRIPT
            unchanged_package = dict(expected)
            unchanged_package['mat_render_action.py'] = PREVIOUS_PACKAGE_ACTION
            unchanged_jst = dict(expected)
            unchanged_jst['mat_render_action.py'] = PREVIOUS_JST_FRAMING_ACTION
            unchanged_framing = dict(expected)
            unchanged_framing['mat_render_action.py'] = PREVIOUS_FRAMING_ACTION
            unchanged_selection = dict(expected)
            unchanged_selection['mat_render_action.py'] = PREVIOUS_SELECTION_ACTION
            unchanged_clearance = dict(expected)
            unchanged_clearance['mat_render_action.py'] = PREVIOUS_CLEARANCE_ACTION
            radial_led = recipe.get('family') == 'led' and recipe.get('package', '').startswith('radial_')
            previous = dict(expected)
            previous.pop(LARGE_BLENDER_SCRIPT.name, None)
            previous['mat_render_action.py'] = PREVIOUS_ACTION
            legacy = dict(previous)
            legacy['mat_blender.py'] = '4151d7dcc899d6cae505d8f85fc7c39c011e01de8c96b549bac09358b92b9ec0'
            legacy['mat_render_action.py'] = 'f4dcc5d6599879329a7027904a8c802a40669a57105d3ae53ff5bf4879062424'
            changed_selection = needs_large_mat(folder) and footprint_extent(folder) <= 70
            if ((model != TERMINAL_4UCON_MODEL and recorded == unchanged_4ucon) or
                (model != IDC_BOX_HEADER_MODEL and recorded == unchanged_idc) or
                recorded in (unchanged_texture_hook, unchanged_wide, unchanged_package, unchanged_jst, unchanged_framing,
                             unchanged_selection, unchanged_clearance) or
                (not changed_selection and (recorded == previous or
                 (not radial_led and recorded == legacy)))):
                expected = recorded
        return (recorded == expected and
                all(digest(folder / name) == manifest['artifacts'][name] for name in OUTPUTS))
    except (OSError, KeyError, TypeError, ValueError):
        return False


def build(directory):
    from PIL import Image
    directory = Path(directory).resolve()
    folder = directory / 'data/display_render'
    if current(folder):
        print(f'Reused measuring-mat view for {directory.name}')
        return
    fingerprint = inputs(folder)
    plain = json.loads((folder / 'manifest.json').read_bytes())
    if plain['part_id'] != directory.name or plain['purpose'] != 'display_only':
        raise ValueError('Studio manifest does not describe this part')
    for name in ('render.png', 'preview.webp'):
        if digest(folder / name) != plain['artifacts'][name]['sha256']:
            raise ValueError(f'Studio render changed: {name}')
    pixels = plain['recipe']['output']['pixels']
    with tempfile.TemporaryDirectory(prefix='.mat-', dir=folder) as temporary:
        scratch = Path(temporary)
        subprocess.run([os.environ.get('OOMP_DETAILED_RENDER_PYTHON', cad_python()), '-m',
                        'kicad_agents.mat_package', str(directory), str(scratch)], cwd=ROOT, check=True)
        renderer = renderer_for(folder)
        subprocess.run([blender_path(), '-b', str(SCENE), '--python-exit-code', '1',
                        '-P', str(Path(__file__).with_name('render_device.py')),
                        '-P', str(renderer), '--', str(scratch), str(pixels)], check=True)
        with Image.open(scratch / 'mat.png') as image:
            if image.size != (pixels, pixels):
                raise ValueError('Unexpected measuring-mat image size')
            size = plain['recipe']['output']['thumbnail_pixels']
            image.thumbnail((size, size), Image.Resampling.LANCZOS)
            image.convert('RGB').save(scratch / 'mat_preview.webp', quality=90, method=6)
        view = json.loads((scratch / 'view.json').read_bytes())
        manifest = {'part_id': directory.name, 'inputs': fingerprint, 'view': view,
                    'marking': plain['marking']['text'],
                    'artifacts': {name: digest(scratch / name) for name in OUTPUTS}}
        (scratch / 'mat_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
        if inputs(folder) != fingerprint:
            raise RuntimeError('Mat or package inputs changed during rendering')
        for name in (*OUTPUTS, 'mat_manifest.json'):
            (scratch / name).replace(folder / name)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--kwargs', help='Roboclick action details')
    group.add_argument('--part', help='Catalogue part ID')
    args = parser.parse_args()
    build(json.loads(args.kwargs)['directory'] if args.kwargs else ROOT / 'parts' / args.part)
