"""Stage or render the independently checked OPSCO SK6805-EC15 display model."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

import numpy as np
import yaml
from kicad_agents import display_model_sk6805_ec15 as geometry
from kicad_agents import display_render as renderer

PART = 'electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15'
MODEL = 'kicad_agents/display_model_sk6805_ec15.py'
EVIDENCE = 'parts/electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15/data/datsheet.pdf'


def recipe():
    source = renderer.ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    # Manufacturer drawing p. 4 gives 0.65 nominal, tolerance +/- 0.1 mm.
    if record.get('dimensions_mm') != {'length': 1.5, 'width': 1.5, 'maximum_height': .75}:
        raise ValueError('The checked package dimensions changed')
    return {
        'schema_version': 1, 'family': 'led', 'package': 'sk6805_ec15',
        'represented_manufacturer': 'Guangdong OPSCO Technology', 'represented_mpn': 'SK6805-EC15',
        'model': {'relative_path': MODEL, 'sha256': renderer.digest(renderer.ROOT / MODEL),
                  'source_url': 'https://www.opscoled.com/',
                  'copyright': 'OOMP drawing-based display illustration', 'license': 'Project source; display only',
                  'expected_bounds_mm': [1.5, 1.5, .65], 'dimension_tolerance_mm': .01,
                  'required_roles': ['ceramic', 'coating', 'termination', 'pin_indicator']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'OPSCO SK6805-EC15-001 datasheet, pages 3-4',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'No printed code shown; four corner terminals, underside orientation mark and internal chip indicated.'},
        'appearance_status': ('Drawing-based 1.5 x 1.5 x 0.65 mm unpowered RGB LED with translucent cover, four corner terminals and visible chip. Internal shapes, pad materials and wire bonds are simplified; illustration, not manufacturer CAD.'),
        'disable_bump_for': ['ceramic', 'coating', 'termination', 'pin_indicator'],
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
        print('OPSCO SK6805-EC15 recipe staged')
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
        lens.update({'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.96, .96, .98]},
                     'roughness': .08, 'spec_trans': .91, 'eta': 1.5})
        green = scene['pin_indicator']['bsdf']
        green['diffuse_reflectance'] = {'type': 'rgb', 'value': [.06, .07, .055]}
        scene['ceramic']['bsdf']['diffuse_reflectance'] = {'type': 'rgb', 'value': [.025, .045, .025]}
        scene['termination']['bsdf']['base_color'] = {'type': 'rgb', 'value': [.68, .69, .65]}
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


