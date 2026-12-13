"""Stage or render the independently checked OPSCO SK6812MINI-E display model."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

import numpy as np
import yaml
from kicad_agents import display_model_opsco_sk6812minie as geometry
from kicad_agents import display_render as renderer

PART = 'electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e'
ANCHOR = 'electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e'
MODEL = 'kicad_agents/display_model_opsco_sk6812minie.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_OPSCO_SK6812MINIE_PHOTO_REVIEW.md'


def recipe():
    source = renderer.ROOT / 'parts_source' / ANCHOR
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    if (record.get('part_number_manufacturer') != 'SK6812MINI-E'
            or record.get('part_number_lcsc') != 'C5149201'):
        raise ValueError('Reviewed identity or drawing changed')
    return {
        'schema_version': 1, 'family': 'led', 'package': 'opsco_sk6812minie',
        'represented_manufacturer': 'OPSCO Optoelectronics', 'represented_mpn': 'SK6812MINI-E' ,
        'model': {'relative_path': MODEL, 'sha256': renderer.digest(renderer.ROOT / MODEL),
                  'source_url': 'https://www.lcsc.com/product-detail/C5149201.html',
                  'copyright': 'OOMP photo-informed display illustration', 'license': 'Project source; display only',
                  'expected_bounds_mm': [5.88, 2.8, 1.78], 'dimension_tolerance_mm': .01,
                  'required_roles': ['coating', 'termination', 'ceramic', 'pin_indicator']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'LCSC C5149201 listing and photographs; linked SK6812MINI-E-012 drawing page 4',
                                 'source_record': f'parts_source/{ANCHOR}/working.yaml'},
                    'appearance_status': 'Chamfer at ground corner follows the linked manufacturer drawing.'},
        'appearance_status': ('Photo-informed and drawing-based LED: body 3.2 x 2.8 x 1.78 mm and 5.88 mm lead span. The catalogue 3535 name and 3.5 mm source dimensions conflict with the listing. The -012 drawing is an approximate listed variant and its pin numbering conflicts with the catalogue; optical details and lead profiles are simplified; not manufacturing CAD.'),
        'disable_bump_for': ['coating', 'termination', 'ceramic', 'pin_indicator'],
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
        print('OPSCO SK6812MINI-E recipe staged')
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
        def replace(role, value):
            material = scene[role]['bsdf']
            material.clear()
            material.update(value)
        replace('coating', {'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.85, .85, .82]}, 'roughness': .12, 'spec_trans': .80, 'eta': 1.5})
        replace('ceramic', {'type': 'roughplastic', 'diffuse_reflectance': {'type': 'rgb', 'value': [.78, .77, .70]}, 'alpha': .3, 'int_ior': 1.5})
        replace('termination', {'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.61, .65, .70]}, 'metallic': 1., 'roughness': .24})
        replace('pin_indicator', {'type': 'roughplastic', 'diffuse_reflectance': {'type': 'rgb', 'value': [.06, .06, .06]}, 'alpha': .4, 'int_ior': 1.48})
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
