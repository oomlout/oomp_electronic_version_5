"""Render reviewed JST PH SM4 side-entry connectors with the catalogue studio."""
import argparse
import hashlib
import json
from importlib import import_module
from pathlib import Path

import numpy as np
import yaml

from kicad_agents import display_model_jst_ph_sm4_side as geometry
from kicad_agents import display_render as renderer


POSITIONS = range(2, 15)
MODEL = Path('kicad_agents/display_model_jst_ph_sm4_side.py')
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_JST_PH_SMT_SIDE_ENTRY_RESEARCH.md')
DRAWING_SHA = '447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96'


def part_id(positions):
    return f'electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_{positions}_pin_jst_s{positions}b_ph_sm4_tb'


def prepare_for(positions, recipes):
    part = part_id(positions)
    mpn = f'S{positions}B-PH-SM4-TB'
    footprint = f'Connector_JST:JST_PH_{mpn}_1x{positions:02}-1MP_P2.00mm_Horizontal'
    source = Path('parts_source') / part / 'working.yaml'
    record = yaml.safe_load((renderer.ROOT / source).read_bytes())
    drawing = renderer.ROOT / 'parts' / part / 'data/datasheet.pdf'
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != mpn
            or (record.get('kicad') or {}).get('machine_solder') != footprint
            or renderer.digest(drawing) != DRAWING_SHA):
        raise ValueError(f'Exact JST source, footprint or drawing differs for {part}')
    return {
        'schema_version': 1, 'family': 'connector', 'package': f'jst_ph_sm4_side_{positions}p',
        'represented_manufacturer': 'JST', 'represented_mpn': mpn,
        'model': {
            'relative_path': MODEL.as_posix(), 'sha256': renderer.digest(renderer.ROOT / MODEL),
            'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL.as_posix(),
            'copyright': 'Procedural model generated in this repository',
            'license': 'Project source; procedural display geometry',
            'expected_bounds_mm': [2 * positions + 3.9, 8.6, 5.5], 'dimension_tolerance_mm': .015,
            'required_roles': ['coating', 'termination'],
        },
        'marking': {
            'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
            'evidence': {'file': EVIDENCE.as_posix(), 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                         'document': 'JST PH SMT drawing page 4 and KiCad footprint',
                         'source_record': source.as_posix()},
            'appearance_status': 'Moulded recess above circuit one on the mating face.',
        },
        'disable_bump_for': ['coating', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': (
            f'Procedural JST PH {positions}-position side-entry SMT illustration with ivory housing and '
            'tin-coloured contacts. Overall size, pitch, reinforcement locations and circuit-one indication '
            'follow the drawing and KiCad footprint. Internal, terminal and latch details are illustrative.'
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positions', type=int, choices=POSITIONS)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if args.output.exists() and (not args.output.is_dir() or any(args.output.iterdir())):
        raise FileExistsError(f'Existing output preserved at {args.output}')

    queue = import_module(f'kicad_agents.display_render_jst_ph_sm4_side_{args.positions}p_queue')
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

    def load_with_ivory(scene, *args, **kwargs):
        body = scene.get('coating', {}).get('bsdf', {}).get('body', {})
        if body.get('diffuse_reflectance') != {'type': 'rgb', 'value': [.016, .019, .024]}:
            raise ValueError('Unexpected housing material')
        body['diffuse_reflectance'] = {'type': 'rgb', 'value': [.48, .47, .40]}
        seen.append(True)
        return original_load(scene, *args, **kwargs)

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    mi.load_dict = load_with_ivory
    try:
        renderer.generate(queue.PART, output=str(args.output), pixels=args.pixels, samples=args.samples, force=True)
    finally:
        renderer.locate_model = original_locate
        renderer.load_coloured_step = original_geometry
        mi.load_dict = original_load

    if len(seen) != 1 or any(renderer.digest(path) != hashes[key] for key, path in inputs.items()):
        raise RuntimeError('Model, queue or adapter changed during rendering')
    path = args.output / 'manifest.json'
    manifest = json.loads(path.read_bytes())
    manifest['model'].update(hashes, material_note='Ivory housing and tin-coloured contacts follow the family drawing.')
    fingerprint = manifest['input_fingerprint'] + ''.join(hashes.values())
    manifest['input_fingerprint'] = hashlib.sha256(fingerprint.encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
