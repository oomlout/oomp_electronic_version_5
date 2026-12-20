"""Prepare a guarded generic SMD LED illustration with a cathode bar.

Use only for unbranded, two-terminal 0201--1206 source records that explicitly
specify a clear or tinted lens. The KiCad body and the neutral lens material
are illustrations; neither asserts manufacturer-specific construction.
"""
import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

import yaml
from kicad_agents import display_render as renderer
from kicad_agents import display_render_generic_smd_bar_geometry as geometry

ROOT = renderer.ROOT
GEOMETRY = Path(geometry.__file__)
EVIDENCE = ROOT / 'kicad_agents/component_records/DISPLAY_RENDER_GENERIC_SMD_BAR_PREPARATION.md'
SIZES = {
    '0201': ((.6, .3), 'LED_0201_0603Metric'),
    '0402': ((1., .5), 'LED_0402_1005Metric'),
    '0603': ((1.6, .8), 'LED_0603_1608Metric'),
    '0805': ((2., 1.25), 'LED_0805_2012Metric'),
    '1206': ((3.2, 1.6), 'LED_1206_3216Metric'),
}
COLOURS = {'', 'blue', 'green', 'red', 'white', 'yellow'}


def recipe(part):
    match = re.fullmatch(r'electronic_led_(0201|0402|0603|0805|1206)_(?:(blue|green|red|white|yellow)_)?(clear|tint)', part)
    if not match:
        raise ValueError('Select an exact generic two-terminal LED with an explicit lens treatment')
    size, colour, treatment = match.groups()
    colour = colour or ''
    source = ROOT / 'parts_source' / part / 'working.yaml'
    record = yaml.safe_load(source.read_bytes())
    dimensions, footprint = SIZES[size]
    if (record.get('taxonomy_3') != size or (record.get('taxonomy_4') or '') != colour
            or record.get('taxonomy_5') != treatment or colour not in COLOURS
            or record.get('manufacturer') not in (None, '')
            or record.get('part_number_manufacturer') not in (None, '')
            or record.get('dimensions_mm') != {'length': dimensions[0], 'width': dimensions[1]}
            or (record.get('kicad') or {}).get('machine_solder') != 'LED_SMD:' + footprint):
        raise ValueError('Generic source identity, footprint or dimensions changed')
    recipes = json.loads(renderer.RECIPES.read_bytes())
    base = recipes['electronic_led_' + size]
    model = copy.deepcopy(base['model'])
    if renderer.digest(renderer.locate_model(model['relative_path'])) != model['sha256']:
        raise ValueError('Reviewed KiCad package model changed')
    model['cathode_geometry_sha256'] = renderer.digest(GEOMETRY)
    lens = [.32, .32, .32] if treatment == 'tint' else [.78, .78, .76]
    emission = colour + '-emitting' if colour else 'emission colour unspecified'
    material = ('The neutral grey tint is illustrative; the actual tint hue and darkness are unspecified.'
                if treatment == 'tint' else 'The clear unpowered lens material is illustrative.')
    return {
        'schema_version': 1, 'family': 'led', 'package': 'generic_smd_' + size,
        'represented_manufacturer': 'Unspecified',
        'represented_mpn': f'generic {size} {colour} {treatment} LED'.replace('  ', ' '),
        'model': model, 'unlit_lens_linear_rgb': lens,
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'appearance_status': 'A green underside bar at pad 1 indicates the generic cathode.',
                    'evidence': {'file': EVIDENCE.relative_to(ROOT).as_posix(),
                                 'sha256': renderer.digest(EVIDENCE),
                                 'document': 'Generic SMD LED cathode convention and footprint review',
                                 'source_record': f'parts_source/{part}/working.yaml'}},
        'appearance_status': (f'Generic {size} {emission} LED, unpowered with a {treatment} lens. '
                              f'{material} The package shape and height are KiCad display geometry, '
                              'not a measured manufacturer part. Internal die and bond wire are omitted. '
                              'Pin 1 is the cathode, shown by the illustrative green bar on the underside.'),
        'disable_bump_for': ['ceramic', 'termination', 'pin_indicator'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
    }


def stage(part):
    candidate = recipe(part)
    path = renderer.RECIPES
    original = path.read_bytes()
    recipes = json.loads(original)
    if part in recipes and recipes[part] != candidate:
        raise ValueError('Existing recipe differs; preserve it')
    if (ROOT / 'parts' / part / 'data/display_render/render.png').exists():
        raise ValueError('Existing render must be preserved')
    recipes[part] = candidate
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            temp = Path(f.name)
            f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf8'))
            f.flush()
            os.fsync(f.fileno())
        if path.read_bytes() != original:
            raise RuntimeError('Recipes changed during staging')
        os.replace(temp, path)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part')
    parser.add_argument('--stage', action='store_true')
    parser.add_argument('--output')
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    candidate = recipe(args.part)
    if args.stage:
        stage(args.part)
        print(args.part, 'staged')
        return
    if not args.output:
        print(args.part, 'source checks passed')
        return
    out = Path(args.output)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError('Existing output preserved')
    if json.loads(renderer.RECIPES.read_bytes()).get(args.part) != candidate:
        raise ValueError('Recipe or evidence changed since staging')
    material_adapter_hash = renderer.digest(__file__)
    import mitsuba as mi
    original = mi.load_dict
    seen = []

    def with_green_cathode(scene, *a, **kw):
        green = scene['pin_indicator']['bsdf']
        green['diffuse_reflectance'] = {'type': 'rgb', 'value': [.015, .34, .025]}
        seen.append(True)
        return original(scene, *a, **kw)

    renderer.load_coloured_step = geometry.load
    mi.load_dict = with_green_cathode
    try:
        renderer.generate(args.part, output=out, pixels=args.pixels, samples=args.samples, force=True)
    finally:
        mi.load_dict = original
    if (len(seen) != 1 or renderer.digest(GEOMETRY) != candidate['model']['cathode_geometry_sha256']
            or renderer.digest(__file__) != material_adapter_hash):
        raise RuntimeError('Cathode geometry changed during render')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    adapter_hash = renderer.digest(GEOMETRY)
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['material_adapter_sha256'] = material_adapter_hash
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash + material_adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
