"""Stage and render the ST DB4 with its documented blue body coat."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

import numpy as np
from kicad_agents import display_model_st_db4 as geometry
from kicad_agents import display_render as renderer

PART = 'electronic_diode_diac_do_35_stmicroelectronics_db4'
MODEL = 'kicad_agents/display_model_st_db4.py'
EVIDENCE = f'parts_source/{PART}/datasheet.pdf'


def recipe():
    return {
        'schema_version': 1, 'family': 'diode', 'package': 'st_db4_do35',
        'represented_manufacturer': 'STMicroelectronics', 'represented_mpn': 'DB4',
        'model': {'relative_path': MODEL, 'sha256': renderer.digest(renderer.ROOT / MODEL),
                  'source_url': 'https://www.st.com/resource/en/datasheet/db3.pdf',
                  'copyright': 'OOMP drawing-based display illustration', 'license': 'Project source; display only',
                  'expected_bounds_mm': [15.8, 1.75, 1.75], 'dimension_tolerance_mm': .01,
                  'required_roles': ['coating', 'termination']},
        'marking': {'policy': 'illustrative_literal', 'text': 'DB4', 'font_file': 'arialbd.ttf',
                    'maximum_width_mm': 2.2, 'maximum_height_mm': .75,
                    'evidence': {'file': EVIDENCE, 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'ST DB3 DB4 SMDB3 datasheet, pages 3 and 4'},
                    'appearance_status': 'DB4 marking and blue body coat are specified; shade and typography are illustrative.'},
        'appearance_status': ('Drawing-based DB4 DIAC: blue body 3.8 x 1.75 mm; 0.5 mm diameter leads '
                              'trimmed to 6 mm, versus at least 28 mm as supplied. Bidirectional device; '
                              'no cathode band. Shape and ink are illustrative, not manufacturer CAD.'),
        'disable_bump_for': ['coating'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 512}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', action='store_true')
    parser.add_argument('--output')
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    original = renderer.RECIPES.read_bytes()
    recipes = json.loads(original)
    candidate = recipe()
    if args.stage:
        if PART in recipes and recipes[PART] != candidate:
            raise ValueError('Existing recipe differs; preserve it')
        if (renderer.ROOT / 'parts' / PART / 'data/display_render/render.png').exists():
            raise ValueError('Existing display render must be left untouched')
        recipes[PART] = candidate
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
    if recipes.get(PART) != candidate:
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

    import mitsuba as mi
    original_load = mi.load_dict
    seen = []

    def blue_body(scene, *a, **kw):
        scene['coating']['bsdf']['body']['diffuse_reflectance'] = {'type': 'rgb', 'value': [.025, .10, .48]}
        seen.append(True)
        return original_load(scene, *a, **kw)

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    mi.load_dict = blue_body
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
