"""Render the checked MDD 1A7G rectifier with drawing-based geometry."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

import numpy as np

from kicad_agents import display_model_mdd_r1 as geometry
from kicad_agents import display_render as renderer

MODEL = 'kicad_agents/display_model_mdd_r1.py'
ID = 'electronic_diode_rectifier_r_1_mdd_microdiode_semiconductor_1a7g'
EVIDENCE = f'parts_source/{ID}/datasheet.pdf'
IDS = {ID: '1A7G'}


def recipe(part):
    return {
        'schema_version': 1, 'family': 'diode', 'package': 'mdd_r_1',
        'represented_manufacturer': 'MDD Microdiode Semiconductor', 'represented_mpn': '1A7G',
        'model': {'relative_path': MODEL, 'sha256': renderer.digest(renderer.ROOT / MODEL),
                  'source_url': 'https://jlcpcb.com/partdetail/C3057',
                  'copyright': 'OOMP drawing-based display illustration', 'license': 'Project source; display only',
                  'expected_bounds_mm': [15.2, 2.45, 2.45], 'dimension_tolerance_mm': .01,
                  'required_roles': ['coating', 'termination', 'pin_indicator']},
        'marking': {'policy': 'illustrative_literal', 'text': 'MDD\n1A7G',
                    'font_file': 'arialbd.ttf', 'maximum_width_mm': 1.9,
                    'maximum_height_mm': 1.1, 'offset_x_mm': .3,
                    'evidence': {'file': EVIDENCE, 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'MDD 1A1G-1A7G datasheet, page 1'},
                    'appearance_status': 'Device code and cathode stripe follow MDD; typography and stripe width are illustrative.'},
        'appearance_status': ('Drawing-based R-1 body 3.20 x 2.45 mm, leads 0.60 mm diameter trimmed to 6 mm; supplied leads are at least 25.4 mm. '
                              'Band width and edge geometry are illustrative; this is not manufacturer CAD.'),
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 512}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=IDS)
    parser.add_argument('--stage', action='store_true')
    parser.add_argument('--output')
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    original = renderer.RECIPES.read_bytes()
    recipes = json.loads(original)
    candidate = recipe(args.part)
    if args.stage:
        if args.part in recipes and recipes[args.part] != candidate:
            raise ValueError('Existing recipe differs; preserve it')
        if (renderer.ROOT / 'parts' / args.part / 'data/display_render/render.png').exists():
            raise ValueError('Existing display render must be left untouched')
        recipes[args.part] = candidate
        temp = None
        try:
            with tempfile.NamedTemporaryFile(dir=renderer.RECIPES.parent, delete=False) as handle:
                temp = Path(handle.name)
                handle.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf8'))
                handle.flush()
                os.fsync(handle.fileno())
            if renderer.RECIPES.read_bytes() != original:
                raise RuntimeError('Recipes changed during preparation')
            os.replace(temp, renderer.RECIPES)
        finally:
            if temp is not None and temp.exists():
                temp.unlink()
        return
    if not args.output:
        parser.error('--output is required')
    out = Path(args.output)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError('Existing output preserved')
    if recipes.get(args.part) != candidate:
        raise ValueError('Recipe or evidence changed since staging')
    model_file = renderer.ROOT / MODEL
    model_hash, adapter_hash = renderer.digest(model_file), renderer.digest(__file__)

    def locate(relative, model_root=None):
        if relative != MODEL or model_root is not None:
            raise ValueError('Unexpected model')
        return model_file

    def load(path, specification):
        if path != model_file or specification['sha256'] != model_hash:
            raise ValueError('Model changed')
        groups, lower, upper, counts = geometry.build()
        if not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.001):
            raise ValueError('Model dimensions changed')
        return groups, lower, upper, counts

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    renderer.generate(args.part, output=out, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(model_file) != model_hash or renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Display model or adapter changed while rendering')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model'].update(generator_sha256=model_hash, adapter_sha256=adapter_hash)
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
