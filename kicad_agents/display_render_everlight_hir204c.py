"""Stage or render the independently checked Everlight HIR204C display model."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

import numpy as np
import yaml
from kicad_agents import display_model_everlight_hir204c as geometry
from kicad_agents import display_render as renderer

PART = 'electronic_led_3_mm_infrared_850nm_clear_everlight_hir204c'
ANCHOR = 'electronic_led_3_mm_infrared_850nm_clear_everlight_hir204c'
MODEL = 'kicad_agents/display_model_everlight_hir204c.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_EVERLIGHT_HIR204C_REVIEW.md'


def recipe():
    source = renderer.ROOT / 'parts_source' / ANCHOR
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    if (record.get('part_number_manufacturer') != 'HIR204C'
            or renderer.digest(source / 'datasheet.pdf') != 'fbe5faea5537abf1caf891c163b0723c2731771e7d56945255589b7c3a954bba'):
        raise ValueError('Reviewed identity or drawing changed')
    return {
        'schema_version': 1, 'family': 'led', 'package': 'radial_3mm_hir204c',
        'represented_manufacturer': 'Everlight', 'represented_mpn': 'HIR204C' ,
        'model': {'relative_path': MODEL, 'sha256': renderer.digest(renderer.ROOT / MODEL),
                  'source_url': 'https://www.lcsc.com/product-detail/C5118.html',
                  'copyright': 'OOMP drawing-based display illustration', 'license': 'Project source; display only',
                  'expected_bounds_mm': [3.7, 4.0, 31.6], 'dimension_tolerance_mm': .01,
                  'required_roles': ['coating', 'termination']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'Everlight HIR204C specification, pages 2 and 6',
                                 'source_record': f'parts_source/{ANCHOR}/working.yaml'},
                    'appearance_status': 'Cathode is identified by the shorter lead and flange flat.'},
        'appearance_status': ('Drawing-based clear infrared LED with full-length leads. Interior features, flat depth and finish are illustrative; the catalogue height differs from the manufacturer drawing.'),
        'disable_bump_for': ['coating', 'termination'],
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
        print('Everlight HIR204C recipe staged')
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

    import mitsuba as mi
    original_load = mi.load_dict
    seen = []

    def with_reviewed_materials(scene, *a, **kw):
        lens = scene['coating']['bsdf']
        lens.clear()
        lens.update({'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.78, .78, .76]},
                     'roughness': .19, 'spec_trans': .65, 'eta': 1.5})
        seen.append(True)
        return original_load(scene, *a, **kw)

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    mi.load_dict = with_reviewed_materials
    try:
        renderer.generate(PART, output=out, pixels=args.pixels, samples=args.samples, force=True)
    finally:
        mi.load_dict = original_load
    if len(seen) != 1 or renderer.digest(model_file) != model_hash or renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Display model or adapter changed while rendering')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model'].update(generator_sha256=model_hash, adapter_sha256=adapter_hash)
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
