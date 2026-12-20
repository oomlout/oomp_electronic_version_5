"""Stage and render the individually reviewed MDD KBPC610 illustration."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

import numpy as np
import yaml
from kicad_agents import display_model_mdd_br6 as geometry
from kicad_agents import display_render as renderer

PART = 'electronic_diode_bridge_rectifier_br_6_mdd_microdiode_semiconductor_kbpc610'
MODEL = 'kicad_agents/display_model_mdd_br6.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_MDD_BR6_REVIEW.md'
BOUNDS = [15.2, 15.2, 25.4515]


def recipe():
    source = renderer.ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    if renderer.digest(renderer.ROOT / 'parts_source/electronic_diode_bridge_rectifier_br_6_mdd_microdiode_semiconductor_kbpc608/datasheet.pdf') != '3d6f07723d49921df5d5dc3b2c30ee2fb9ae1a58073aa5f320d713c6264288e5':
        raise ValueError('Manufacturer drawing changed')
    if (record.get('part_number_manufacturer') != 'KBPC610'
            or record.get('manufacturer') != 'MDD(Microdiode Semiconductor)'
            or record.get('part_number_lcsc') != 'C3085'):
        raise ValueError('Reviewed exact identity changed')
    return {
        'schema_version': 1, 'family': 'diode', 'package': 'mdd_br6',
        'represented_manufacturer': 'MDD(Microdiode Semiconductor)', 'represented_mpn': 'KBPC610',
        'model': {'relative_path': MODEL, 'sha256': renderer.digest(renderer.ROOT / MODEL),
                  'source_url': 'https://www.lcsc.com/product-detail/C3085.html',
                  'copyright': 'OOMP drawing-based display illustration', 'license': 'Project source; display only',
                  'expected_bounds_mm': BOUNDS, 'dimension_tolerance_mm': .01,
                  'required_roles': ['coating', 'termination', 'pin_indicator']},
        'marking': {'policy': 'verified_literal', 'text': 'MDD\nKBPC610', 'font_file': 'arialbd.ttf',
                    'maximum_width_mm': 4.0, 'maximum_height_mm': 1.8, 'physical_aspect': True, 'offset_x_mm': 4.2,
                    'evidence': {'file': EVIDENCE, 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'MDD KBPC6005 through KBPC610 specification, page 1',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'MDD specifies the marking and depicts plus, minus and AC symbols; print style and layout are illustrative.'},
        'appearance_status': ('Drawing-based BR-6 body 15.2 x 15.2 x 6.35 mm, 10.8 mm pin pitch and 19.1 mm leads. The screw hole, finish and marking layout are illustrative; not manufacturing CAD. The catalogue dimensions and selected flat-tab footprint are incompatible with the manufacturer drawing.'),
        'disable_bump_for': ['coating', 'termination', 'pin_indicator'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480}}


def stage():
    path = renderer.RECIPES
    original = path.read_bytes()
    recipes = json.loads(original)
    candidate = recipe()
    if PART in recipes and recipes[PART] != candidate:
        raise ValueError('Existing recipe differs; preserve it')
    if (renderer.ROOT / 'parts' / PART / 'data/display_render/render.png').exists():
        raise ValueError('Existing display render must be left untouched')
    recipes[PART] = candidate
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            temp = Path(f.name)
            f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf8'))
            f.flush()
            os.fsync(f.fileno())
        if path.read_bytes() != original:
            raise RuntimeError('Recipes changed during preparation')
        os.replace(temp, path)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', action='store_true')
    parser.add_argument('--output')
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if args.stage:
        stage()
        print('KBPC610 recipe staged; preview review required')
        return
    if not args.output:
        parser.error('--output is required')
    out = Path(args.output)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError('Existing output preserved')
    if json.loads(renderer.RECIPES.read_bytes()).get(PART) != recipe():
        raise ValueError('Recipe or evidence changed since staging')
    model_file = renderer.ROOT / MODEL
    adapter_hash = renderer.digest(__file__)
    model_hash = renderer.digest(model_file)

    def locate(relative, model_root=None):
        if relative != MODEL or model_root is not None:
            raise ValueError('Unexpected model')
        return model_file

    def load(path, specification):
        if path != model_file or specification['sha256'] != model_hash:
            raise ValueError('Model changed')
        groups, lower, upper, counts = geometry.build()
        if not np.allclose(upper - lower, BOUNDS, atol=.001):
            raise ValueError('Model dimensions changed')
        return groups, lower, upper, counts

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    renderer.generate(PART, output=out, pixels=args.pixels, samples=args.samples, force=True)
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
