"""Guarded recipes for four drawing-checked vertical OOBB headers."""
import json
import os
from pathlib import Path
import tempfile

import yaml
from kicad_agents.display_render import ROOT, RECIPES, digest

MODEL = 'kicad_agents/display_model_oobb_vertical.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_HEADER_OOBB_VERTICAL_7_10_SOURCE_CHECK.md'
DRAWING_SHA = '68ed67cc43fa488827e50a944b13b6c45f0f91fb9fdbbd92586e278e0bf2869c'
PARTS = {
    '7': ('7_row_9_position_7_contact', 9, [2, 3, 4, 5, 6, 7, 8], 'aa5fd716a99dc7bf2056d4a617ef629331b12779cda7a21e7300c9340ecb4cab'),
    '8': ('8_row_10_position_8_contact', 10, [2, 3, 4, 5, 6, 7, 8, 9], 'ca8f06785d2e6d4bf36ee9a5992ebf0f926ac07a54f28d031d4f4ed4462a2887'),
    '9': ('9_row_11_position_9_contact', 11, [2, 3, 4, 5, 6, 7, 8, 9, 10], '817e07b4ab772214e331709f265159b94dff7df150504f3815c277bcbb60ff8b'),
    '10': ('10_row_12_position_10_contact', 12, [2, 3, 4, 5, 6, 7, 8, 9, 10, 11], '81688b3b2d92775c7685c4f4f17de0b5ec26c0c45fd4cd7ee61191641480e9c6'),
}


def part_id(key):
    suffix, _, _, _ = PARTS[key]
    return 'electronic_connector_header_oobb_2_54_mm_pitch_vertical_' + suffix


def prepare_for(key, recipes):
    suffix, n, retained, step_hash = PARTS[key]
    part = part_id(key)
    source = ROOT / 'parts_source' / part
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    geometry = json.loads((source / 'model_3d_source.json').read_bytes())
    removed = [i for i in range(1, n + 1) if i not in retained]
    length = round(2.54 * n, 2)
    if (record.get('manufacturer') is not None or record.get('part_number_manufacturer') is not None
        or record.get('dimensions_mm') != {'height': length, 'length': 2.5, 'width': 15.0}
        or record.get('retained_pin_positions') != retained or record.get('removed_pin_positions') != removed
        or record.get('connector_details', {}).get('positions') != n
        or record.get('connector_details', {}).get('contacts') != len(retained)
        or record.get('connector_details', {}).get('removed') != removed
        or geometry.get('positions') != n or geometry.get('retained') != retained
        or geometry.get('removed') != removed or geometry.get('vertical') is not True or geometry.get('datasheet_sha256') != DRAWING_SHA
        or digest(source / 'model_3d.step') != step_hash
        or digest(ROOT / 'parts' / part / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('OOBB identity, contact map, source geometry or drawing changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': f'oobb_vertical_header_2_54_{key}',
        'represented_manufacturer': 'Generic', 'represented_mpn': 'Unspecified',
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'Existing catalogue STEP and project display adapter',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [2.5, 15.0, length], 'dimension_tolerance_mm': .02,
                  'required_roles': ['coating', 'termination'], 'batch_source_sha256': digest(__file__)},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'HOAUC reference drawing and OOBB source map review',
                                 'source_record': f'parts_source/{part}/working.yaml'},
                    'appearance_status': 'Unmarked generic illustration.'},
        'disable_bump_for': ['coating', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': (f'Existing drawing-based upright OOBB header with bottom-to-top contacts at positions {retained}; '
                              f'positions {removed} are empty. Black housing and gold-coloured contacts are illustrative. '
                              'HOAUC drawing is a stock-family reference; exact manufacturer and finish are unspecified. '
                              'Snap grooves and pin bevels are illustrative. Display only.')}


def stage(key):
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    part = part_id(key)
    recipe = prepare_for(key, recipes)
    if part in recipes and recipes[part] != recipe:
        raise ValueError('Existing recipe differs; preserve it for review')
    recipes[part] = recipe
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=RECIPES.parent, delete=False) as f:
            temp = Path(f.name)
            f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
            f.flush()
            os.fsync(f.fileno())
        if RECIPES.read_bytes() != original:
            raise RuntimeError('Recipes changed during staging')
        os.replace(temp, RECIPES)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('key', choices=PARTS)
    parser.add_argument('--add', action='store_true')
    args = parser.parse_args()
    if args.add:
        stage(args.key)
        print('Staged', part_id(args.key))
    else:
        prepare_for(args.key, json.loads(RECIPES.read_bytes()))
        print('Validated candidate', part_id(args.key))
