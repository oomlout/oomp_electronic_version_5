"""Stage or render the checked MDD SM4007PL display illustration."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

import numpy as np
import yaml
from kicad_agents import display_model_mdd_sm4007pl as geometry
from kicad_agents import display_render as renderer

PART = 'electronic_diode_rectifier_sod_123fl_mdd_microdiode_semiconductor_sm4007pl'
ANCHOR = 'electronic_diode_rectifier_sod_123fl_mdd_microdiode_semiconductor_sm4007pl'
MODEL = 'kicad_agents/display_model_mdd_sm4007pl.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_MDD_SM4007PL_REVIEW.md'


def recipe():
    source = renderer.ROOT / 'parts_source' / ANCHOR
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    if renderer.digest(source / 'datasheet.pdf') != '321aae3820d575b241f31f79afeafee600361117c3f9f5cac468d7ad93e55feb':
        raise ValueError('Reviewed manufacturer drawing changed')
    if record.get('dimensions_mm') != {'length': 2.75, 'width': 1.8, 'height': 1.125}:
        raise ValueError('The checked package dimensions changed')
    return {
        'schema_version': 1, 'family': 'diode', 'package': 'mdd_sm4007pl',
        'represented_manufacturer': 'MDD(Microdiode Semiconductor)', 'represented_mpn': 'SM4007PL' ,
        'model': {'relative_path': MODEL, 'sha256': renderer.digest(renderer.ROOT / MODEL),
                  'source_url': 'https://www.lcsc.com/product-detail/C64898.html',
                  'copyright': 'OOMP drawing-based display illustration', 'license': 'Project source; display only',
                  'expected_bounds_mm': [3.725, 1.8, 1.125], 'dimension_tolerance_mm': .01,
                  'required_roles': ['coating', 'termination', 'pin_indicator']},
        'marking': {'policy': 'verified_literal', 'text': 'A7', 'font_file': 'arialbd.ttf',
                    'maximum_width_mm': .75, 'maximum_height_mm': .32, 'offset_x_mm': .2,
                    'evidence': {'file': EVIDENCE, 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'MDD SM4001PL–SM4007PL specification, page 1',
                                 'source_record': f'parts_source/{ANCHOR}/working.yaml'},
                    'appearance_status': 'MDD specifies A7 and illustrates a cathode stripe; typeface and placement are illustrative.'},
        'appearance_status': ('Drawing-based SOD-123FL model using midpoint body 2.75 x 1.8 x 1.125 mm, '
                              'overall lead span 3.725 mm and terminal width 1.0 mm. '
                              'Marking layout, edge details and finish are illustrative; not manufacturing CAD.'),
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
        print('MDD SM4007PL recipe staged')
        return
    if not args.output:
        parser.error('--output is required for rendering')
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
        if not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.001):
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
