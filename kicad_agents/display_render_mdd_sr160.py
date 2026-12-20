"""Stage or render the drawing-based MDD SR160 display illustration."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from kicad_agents import display_model_mdd_do41_08 as geometry
from kicad_agents import display_render as renderer

PART = 'electronic_diode_schottky_do_41_mdd_microdiode_semiconductor_sr160'
MODEL = 'kicad_agents/display_model_mdd_do41_08.py'
EVIDENCE = f'parts_source/{PART}/datasheet.pdf'


def recipe():
    return {
        'schema_version': 1, 'family': 'diode', 'package': 'do_41_bent',
        'represented_manufacturer': 'MDD Microdiode Semiconductor', 'represented_mpn': 'SR160',
        'model': {'relative_path': MODEL, 'sha256': renderer.digest(renderer.ROOT / MODEL),
                  'source_url': 'http://www.microdiode.com/',
                  'copyright': 'OOMP drawing-based display illustration', 'license': 'Project source; display only',
                  'expected_bounds_mm': [10.96, 2.41, 2.705], 'dimension_tolerance_mm': .01,
                  'required_roles': ['coating', 'termination', 'pin_indicator']},
        'marking': {'policy': 'illustrative_literal', 'text': 'MDD\nSR\n160', 'font_file': 'arialbd.ttf',
                    'maximum_width_mm': 2.05, 'maximum_height_mm': 1.25, 'offset_x_mm': .65,
                    'evidence': {'file': EVIDENCE, 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'MDD SR120 through SR1200 datasheet, page 1',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'MDD, SR and 160 appear in the marking-code table; typography and band colour are illustrative.'},
        'appearance_status': ('Drawing-based DO-41 body 4.6 x 2.4 mm and 0.80 mm leads within manufacturer ranges. '
                              'Leads are shortened and bent at 10.16 mm pitch for display; the drawing shows straight leads '
                              'at least 25.4 mm long. Cathode band and logo are illustrative; not manufacturer CAD.'),
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 512}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', action='store_true')
    parser.add_argument('--output')
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if args.stage:
        path = renderer.RECIPES
        original = path.read_bytes()
        recipes = json.loads(original)
        candidate = recipe()
        if PART in recipes and recipes[PART] != candidate:
            raise ValueError('Existing recipe differs; preserve it')
        if (renderer.ROOT / 'parts' / PART / 'data/display_render/render.png').exists():
            raise ValueError('Existing studio render must be left untouched')
        recipes[PART] = candidate
        if path.read_bytes() != original:
            raise RuntimeError('Recipes changed during preparation')
        path.write_text(json.dumps(recipes, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
        return
    if not args.output:
        parser.error('--output is required')
    out = Path(args.output)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError('Existing output preserved')
    if json.loads(renderer.RECIPES.read_bytes()).get(PART) != recipe():
        raise ValueError('Recipe or evidence changed since staging')
    model_file = renderer.ROOT / MODEL
    model_hash = renderer.digest(model_file)
    adapter_hash = renderer.digest(__file__)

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
    renderer.generate(PART, output=out, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(model_file) != model_hash or renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Display model or adapter changed during rendering')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model'].update(generator_sha256=model_hash, adapter_sha256=adapter_hash)
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
