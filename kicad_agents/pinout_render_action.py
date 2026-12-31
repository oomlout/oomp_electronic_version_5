"""Render the marked package and KiCad pinout on a scale-matched sheet."""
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

from kicad_agents import mat_render_action as mat, pinout_sheet as sheet

SCRIPT = Path(__file__).with_name('pinout_blender.py')
OUTPUTS = ('pinout.png', 'pinout_preview.webp', 'pinout.blend')
MANIFEST = 'pinout_manifest.json'
ARTIFACTS = (*OUTPUTS, MANIFEST)


def source_part(folder):
    part = folder.parents[1]
    # External render workers stage just the studio bundle outside the checkout.
    return part if (part/'data/kicad').is_dir() else ROOT/'parts'/part.name


def inputs(folder):
    paths = (folder/'manifest.json', *sheet.sources(source_part(folder)), SCRIPT,
             Path(sheet.__file__), mat.BLENDER_SCRIPT, mat.PACKAGE_SCRIPT, Path(__file__))
    # All inputs here are text. Windows and Unix workers can exchange bundles.
    hashes = {p.name: hashlib.sha256(p.read_bytes().replace(b'\r\n', b'\n')).hexdigest()
              for p in paths}
    ids = sheet.identifiers(source_part(folder))
    hashes['identifiers'] = hashlib.sha256(json.dumps(ids, sort_keys=True).encode()).hexdigest()
    return hashes


def check_studio(folder):
    studio = json.loads((folder/'manifest.json').read_bytes())
    recipe_hash = hashlib.sha256(json.dumps(studio['recipe'], sort_keys=True).encode()).hexdigest()
    if studio['recipe_sha256'] != recipe_hash:
        raise ValueError('Studio recipe changed')
    if studio['part_id'] != folder.parents[1].name or studio['purpose'] != 'display_only':
        raise ValueError('Wrong studio part or purpose')
    for name in ('render.png', 'preview.webp'):
        if mat.digest(folder/name) != studio['artifacts'][name]['sha256']:
            raise ValueError('Studio image changed: ' + name)
    return studio


def current(folder):
    try:
        record = json.loads((folder/MANIFEST).read_bytes())
        return (record['part_id'] == folder.parents[1].name and record['inputs'] == inputs(folder)
                and record['marking'] == check_studio(folder)['marking']['text']
                and all(record['artifacts'][name] == mat.digest(folder/name) for name in OUTPUTS))
    except (OSError, KeyError, ValueError, TypeError, IndexError):
        return False


def complete(folder, recipe):
    """Accept a two-view bundle only when a pin projection is unavailable."""
    if any((folder/name).exists() for name in ARTIFACTS):
        return current(folder)
    if not recipe.get('package'):
        return True
    try:
        plan = sheet.layout(source_part(folder), json.loads((folder/'manifest.json').read_bytes()))
        sheet.print_sheet(plan, None)
    except sheet.UnsupportedLayout:
        return True
    return False


def build(directory, prepared=None):
    from PIL import Image
    part = Path(directory).resolve()
    folder = part/'data/display_render'
    if current(folder):
        print('Reused pinout for', part.name)
        return True
    studio = check_studio(folder)
    with tempfile.TemporaryDirectory(prefix='.pins-', dir=folder) as temp:
        scratch = Path(temp) if prepared is None else prepared
        try:
            if not all(p.is_file() for p in sheet.sources(source_part(folder))):
                raise sheet.UnsupportedLayout('Missing KiCad inputs')
            fingerprint = inputs(folder)
            plan = sheet.layout(source_part(folder), studio)
            sheet.print_sheet(plan, scratch/'paper.png')
        except sheet.UnsupportedLayout as exc:
            print('Skipped pinout for', part.name, '-', exc)
            return False
        (scratch/'sheet.json').write_text(json.dumps(plan), encoding='utf8')
        if prepared is None:
            subprocess.run([os.environ.get('OOMP_DETAILED_RENDER_PYTHON', mat.cad_python()), '-m',
                            'kicad_agents.mat_package', str(part), str(scratch)], cwd=ROOT,
                           check=True, timeout=600)
        output = studio['recipe']['output']
        width = max(output['pixels'], 2304 if len(plan['pins']) > 8 else 2048)
        samples = 8
        subprocess.run([mat.blender_path(), '-b', '--factory-startup', '--python-exit-code', '1',
                        '-P', str(SCRIPT), '--', str(scratch), str(width), str(samples)],
                       check=True, timeout=1800)
        with Image.open(scratch/'pinout.png') as image:
            if image.size != (width, round(width*plan['frame_ratio'])):
                raise ValueError('Unexpected pinout image size')
            size = output['thumbnail_pixels']
            image.thumbnail((size,size), Image.Resampling.LANCZOS)
            image.convert('RGB').save(scratch/'pinout_preview.webp', quality=94, method=6)
        record = dict(part_id=part.name, inputs=fingerprint, view=plan, pixels=width, samples=samples,
                      marking=studio['marking']['text'], marking_note=studio['recipe']['marking'].get('appearance_status'),
                      artifacts={name: mat.digest(scratch/name) for name in OUTPUTS})
        (scratch/MANIFEST).write_text(json.dumps(record, indent=2)+'\n', encoding='utf8')
        if inputs(folder) != fingerprint or check_studio(folder) != studio:
            raise RuntimeError('Pinout inputs changed during render')
        for name in ARTIFACTS:
            (scratch/name).replace(folder/name)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--kwargs', help='Roboclick action details')
    group.add_argument('--part', help='Catalogue part ID')
    args = parser.parse_args()
    build(json.loads(args.kwargs)['directory'] if args.kwargs else ROOT/'parts'/args.part)
