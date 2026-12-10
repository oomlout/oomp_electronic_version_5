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
PACKAGE_SCRIPT = Path(__file__).with_name('mat_package.py')
OUTPUTS = ('mat.png', 'mat_preview.webp')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs(folder):
    return {p.name: digest(p) for p in (folder / 'manifest.json', SCENE, BLENDER_SCRIPT,
                                        PACKAGE_SCRIPT, Path(__file__))}


def current(folder):
    path = folder / 'mat_manifest.json'
    if not path.is_file():
        return False
    try:
        manifest = json.loads(path.read_bytes())
        expected = inputs(folder)
        recorded = manifest['inputs']
        if recorded != expected:
            recipe = json.loads((folder / 'manifest.json').read_bytes())['recipe']
            radial_led = recipe.get('family') == 'led' and recipe.get('package', '').startswith('radial_')
            legacy = dict(expected)
            legacy['mat_blender.py'] = '4151d7dcc899d6cae505d8f85fc7c39c011e01de8c96b549bac09358b92b9ec0'
            legacy['mat_render_action.py'] = 'f4dcc5d6599879329a7027904a8c802a40669a57105d3ae53ff5bf4879062424'
            if not radial_led and recorded == legacy:
                expected = legacy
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
        subprocess.run([blender_path(), '-b', str(SCENE), '--python-exit-code', '1',
                        '-P', str(BLENDER_SCRIPT), '--', str(scratch), str(pixels)], check=True)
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
