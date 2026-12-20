"""Render drawing-based 4UCON 1406 terminal blocks with the catalogue studio."""
import argparse
import hashlib
from importlib import import_module
import json
from pathlib import Path

import numpy as np
import yaml

from kicad_agents import display_model_4ucon_1406 as geometry
from kicad_agents import display_render as renderer


PART_NUMBERS = {4: '17570', 5: '19935', 6: '17581', 7: '17582', 8: '19936'}
MODEL = Path('kicad_agents/display_model_4ucon_1406.py')
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_4UCON_1406_RESEARCH.md')


def part_id(positions):
    return f'electronic_connector_terminal_block_5_mm_pitch_through_hole_{positions}_pin_blue_4ucon_technology_{PART_NUMBERS[positions]}'


def prepare_for(positions):
    mpn = PART_NUMBERS[positions]
    source = Path('parts_source') / part_id(positions) / 'working.yaml'
    record = yaml.safe_load((renderer.ROOT / source).read_bytes())
    dimensions = record.get('connector_dimensions_mm', {})
    if (record.get('manufacturer') != '4UCON Technology' or record.get('part_number_manufacturer') != mpn
            or dimensions.get('pitch') != 5.0 or dimensions.get('positions') != positions
            or dimensions.get('termination') != 'through_hole'):
        raise ValueError(f'Exact 4UCON part record changed for {mpn}')
    return {
        'schema_version': 1, 'family': 'connector', 'package': f'4ucon_1406_{positions}p',
        'represented_manufacturer': '4UCON Technology', 'represented_mpn': mpn,
        'model': {
            'relative_path': MODEL.as_posix(), 'sha256': renderer.digest(renderer.ROOT / MODEL),
            'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL.as_posix(),
            'copyright': 'Procedural model generated in this repository',
            'license': 'Project source; procedural display geometry',
            'expected_bounds_mm': [5.0 * positions + 1, 7.6, 13.5], 'dimension_tolerance_mm': .015,
            'required_roles': ['coating', 'termination'],
        },
        'marking': {
            'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
            'evidence': {'file': EVIDENCE.as_posix(), 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                         'document': f'4UCON series 1406 drawing {mpn}', 'source_record': source.as_posix()},
            'appearance_status': 'The reviewed manufacturer drawing provides no case text or logo.',
        },
        'disable_bump_for': ['coating', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': (
            'Drawing-based display illustration of the blue 4UCON 1406 screw terminal. '
            'Housing width, depth, height, wire openings, pin pitch and lead projection follow the drawing. '
            'Internal parts, mould details, screw finish and blue shade are illustrative.'
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positions', type=int, choices=PART_NUMBERS)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if args.output.exists() and (not args.output.is_dir() or any(args.output.iterdir())):
        raise FileExistsError(f'Existing output preserved at {args.output}')

    queue = import_module(f'kicad_agents.display_render_4ucon_1406_{args.positions}p_queue')
    recipes = json.loads(renderer.RECIPES.read_bytes())
    if recipes.get(queue.PART) != queue.prepare(recipes):
        raise ValueError('Recipe differs from the reviewed candidate')
    model = renderer.ROOT / MODEL
    inputs = {'generator_sha256': model, 'adapter_sha256': Path(__file__), 'queue_sha256': Path(queue.__file__)}
    hashes = {key: renderer.digest(path) for key, path in inputs.items()}

    def locate(relative_path, model_root=None):
        if relative_path != MODEL.as_posix() or model_root is not None:
            raise ValueError('Only the reviewed model is supported')
        return model

    def load(path, specification):
        if path != model or specification.get('sha256') != hashes['generator_sha256']:
            raise ValueError('Procedural model changed')
        groups, lower, upper, counts = geometry.build(args.positions)
        if (set(groups) != {'coating', 'termination'}
                or not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.001, rtol=0)):
            raise ValueError('Model roles or bounds changed')
        return groups, lower, upper, counts

    import mitsuba as mi
    original_load = mi.load_dict
    original_locate = renderer.locate_model
    original_geometry = renderer.load_coloured_step
    seen = []

    def load_with_blue_housing(scene, *positional, **kwargs):
        body = scene.get('coating', {}).get('bsdf', {}).get('body', {})
        if body.get('diffuse_reflectance') != {'type': 'rgb', 'value': [.016, .019, .024]}:
            raise ValueError('Unexpected housing material')
        body['diffuse_reflectance'] = {'type': 'rgb', 'value': [.028, .135, .42]}
        seen.append(True)
        return original_load(scene, *positional, **kwargs)

    mi.load_dict = load_with_blue_housing
    renderer.locate_model = locate
    renderer.load_coloured_step = load
    try:
        renderer.generate(queue.PART, output=str(args.output), pixels=args.pixels, samples=args.samples, force=True)
    finally:
        mi.load_dict = original_load
        renderer.locate_model = original_locate
        renderer.load_coloured_step = original_geometry

    if len(seen) != 1 or any(renderer.digest(path) != hashes[key] for key, path in inputs.items()):
        raise RuntimeError('Model, queue or adapter changed during rendering')
    manifest_path = args.output / 'manifest.json'
    manifest = json.loads(manifest_path.read_bytes())
    manifest['model'].update(hashes, material_note='Blue housing is specified by the drawing. The shade and screw finish are illustrative.')
    fingerprint = manifest['input_fingerprint'] + ''.join(hashes.values())
    manifest['input_fingerprint'] = hashlib.sha256(fingerprint.encode('ascii')).hexdigest()
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
