"""Prepare the twenty-one-to-twenty-five-position equal-pin headers from their existing models."""
import json
import os
from pathlib import Path
import tempfile

import yaml
from kicad_agents.display_render import ROOT, RECIPES, digest

MODEL = 'kicad_agents/display_model_long_header.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_HEADER_LONG_21_25_SOURCE_CHECK.md'
DRAWING_SHA = '68ed67cc43fa488827e50a944b13b6c45f0f91fb9fdbbd92586e278e0bf2869c'
STEP_HASHES = {
    21: 'd807e05fc7146b4b7cad95ce61ec8281a186cd9c6c6fd8fea2c61b1dace977ae',
    22: 'e1da584df6c2a0cd8bddd8004a4b129973b00e0ae6845852f739ef427f7d7d57',
    23: '5151871de03980b9160dc3a40ba4f0465eba2dbea2ee9ec983b5ecacf89ba688',
    24: 'bc105ffa6ac70a35aaec2a5459c2e86836f454c27d75db5fb8b7d99496cc494d',
    25: '1462a18e1a3ccaee21e4d2ada1dc09ccdabfcece79e6a4e6ef43cfa0ae0b5da6',
}

def part_id(n):
    if n not in STEP_HASHES:
        raise ValueError('Part is outside the reviewed batch')
    return f'electronic_connector_header_long_2_54_mm_pitch_through_hole_{n}_pin'


def prepare_for(n, recipes):
    part = part_id(n)
    source = ROOT / 'parts_source' / part
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    geometry = json.loads((source / 'model_3d_source.json').read_bytes())
    length = round(2.54 * n, 2)
    if (record.get('manufacturer') is not None or record.get('part_number_manufacturer') is not None
        or record.get('dimensions_mm') != {'height': 2.5, 'length': length, 'width': 15.0}
        or geometry.get('positions') != n or geometry.get('retained') != list(range(1, n + 1))
        or geometry.get('removed') != [] or geometry.get('datasheet_sha256') != DRAWING_SHA
        or digest(source / 'model_3d.step') != STEP_HASHES[n]
        or digest(ROOT / 'parts' / part / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('Header identity, source geometry or drawing changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': f'long_header_2_54_{n}p',
        'represented_manufacturer': 'Generic', 'represented_mpn': 'Unspecified',
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'Existing catalogue STEP and project display adapter',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [length, 2.5, 15.0], 'dimension_tolerance_mm': .02,
                  'required_roles': ['coating', 'termination'],
                  'batch_source_sha256': digest(__file__)},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'HOAUC reference drawing and existing model review',
                                 'source_record': f'parts_source/{part}/working.yaml'},
                    'appearance_status': 'Unmarked generic illustration.'},
        'disable_bump_for': ['coating', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Existing drawing-based equal-pin model rendered with black housing and illustrative gold contacts. '
                              'HOAUC drawing is a family reference; exact manufacturer and finish are unspecified. '
                              'Snap grooves and pin bevels are illustrative. Display only.')}


def stage(n):
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    part = part_id(n)
    recipe = prepare_for(n, recipes)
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
    parser.add_argument('positions', type=int, choices=sorted(STEP_HASHES))
    parser.add_argument('--add', action='store_true')
    args = parser.parse_args()
    if args.add:
        stage(args.positions)
        print('Staged', part_id(args.positions))
    else:
        prepare_for(args.positions, json.loads(RECIPES.read_bytes()))
        print('Validated candidate', part_id(args.positions))
