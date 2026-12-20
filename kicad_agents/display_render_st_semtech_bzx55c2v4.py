"""Stage or render the checked ST Semtech BZX55C2V4 display illustration."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

import numpy as np
import yaml
from kicad_agents import display_model_st_semtech_bzx55 as geometry
from kicad_agents import display_render as renderer

PART = 'electronic_diode_zener_do_35_st_semtech_bzx55c2v4'
ANCHOR = 'electronic_diode_zener_do_35_st_semtech_bzx55c13'
MODEL = 'kicad_agents/display_model_st_semtech_bzx55.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_ST_SEMTECH_BZX55_REVIEW.md'


def recipe():
    source = renderer.ROOT / 'parts_source' / ANCHOR
    record = yaml.safe_load((renderer.ROOT / 'parts_source' / PART / 'working.yaml').read_bytes())
    if renderer.digest(source / 'datasheet.pdf') != '3ab833a5f9e705aac7850c8cfcd950b5c84b5ec6a32c6ca2dcc2c86bfd9ed70b':
        raise ValueError('Reviewed manufacturer drawing changed')
    if record.get('part_number_manufacturer') != 'BZX55C2V4' or record.get('manufacturer') != 'ST(Semtech)':
        raise ValueError('Reviewed identity changed')
    return {
        'schema_version': 1, 'family': 'diode', 'package': 'st_semtech_bzx55_glass',
        'represented_manufacturer': 'ST(Semtech)', 'represented_mpn': 'BZX55C2V4',
        'model': {'relative_path': MODEL, 'sha256': renderer.digest(renderer.ROOT / MODEL),
                  'source_url': 'https://www.lcsc.com/product-detail/C2504.html',
                  'copyright': 'OOMP drawing-based display illustration', 'license': 'Project source; display only',
                  'expected_bounds_mm': [58.6, 1.802, 1.8016], 'dimension_tolerance_mm': .01,
                  'required_roles': ['coating', 'termination', 'pin_indicator']},
        'marking': {'policy': 'illustrative_literal', 'text': 'BZX55C2V4\nST', 'font_file': 'arialbd.ttf',
                    'maximum_width_mm': 1.9, 'maximum_height_mm': .8, 'offset_x_mm': .3, 'physical_aspect': True,
                    'evidence': {'file': EVIDENCE, 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'Semtech Electronics BZX55C family specification, pages 1–2',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'Black part number, ST brand and cathode band follow the drawing; typography and placement are illustrative.'},
        'appearance_status': ('Illustrative 3.6 x 1.8 mm glass body with 27.5 mm straight leads, within drawing limits. '
                              'Amber finish and internal appearance are illustrative; dimensions are not measured values.'),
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
        print('ST Semtech BZX55C2V4 recipe staged')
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
        if not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.003):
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
