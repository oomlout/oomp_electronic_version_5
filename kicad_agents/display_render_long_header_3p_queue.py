"""Prepare the existing drawing-based three-position long header for studio."""
import json
import os
from pathlib import Path
import tempfile

import yaml
from kicad_agents.display_render import ROOT, digest

PART = 'electronic_connector_header_long_2_54_mm_pitch_through_hole_3_pin'
MODEL = 'kicad_agents/display_model_long_header.py'
STEP = f'parts_source/{PART}/model_3d.step'
STEP_SHA = '1edb0cfc6362563648adce94f96a6e7751fc9f0d0805615b8a7cb3f1258de301'
DRAWING_SHA = '68ed67cc43fa488827e50a944b13b6c45f0f91fb9fdbbd92586e278e0bf2869c'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_HEADER_LONG_1_5_REVIEW.md')


def prepare(recipes):
    source = ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    geometry = json.loads((source / 'model_3d_source.json').read_bytes())
    if (record.get('manufacturer') is not None or record.get('part_number_manufacturer') is not None
        or record.get('dimensions_mm') != {'height': 2.5, 'length': 7.62, 'width': 15.0}
        or geometry.get('positions') != 3 or geometry.get('retained') != [1, 2, 3]
        or geometry.get('removed') != [] or geometry.get('datasheet_sha256') != DRAWING_SHA
        or digest(ROOT / STEP) != STEP_SHA
        or digest(ROOT / 'parts' / PART / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('Header identity, source geometry or drawing changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': 'long_header_2_54_3p',
        'represented_manufacturer': 'Generic', 'represented_mpn': 'Unspecified',
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'Existing catalogue STEP and project display adapter',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [7.62, 2.5, 15.0], 'dimension_tolerance_mm': .02,
                  'required_roles': ['coating', 'termination']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE.as_posix(), 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'HOAUC 40-position reference drawing and existing model review',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'Unmarked generic illustration.'},
        'disable_bump_for': ['coating', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Existing drawing-based equal-pin model rendered with black housing and illustrative gold contacts. '
                              'HOAUC drawing is a family reference; exact manufacturer and finish are unspecified. '
                              'Snap grooves and pin bevels are illustrative. Display only.')}


def main():
    import argparse
    from kicad_agents.display_render import RECIPES
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--add', action='store_true')
    args = parser.parse_args()
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    recipe = prepare(recipes)
    if PART in recipes and recipes[PART] != recipe:
        raise ValueError('Existing recipe differs; preserve it for review')
    recipes[PART] = recipe
    if args.add:
        temp = None
        try:
            with tempfile.NamedTemporaryFile(dir=RECIPES.parent, delete=False) as f:
                temp = Path(f.name)
                f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
                f.flush()
                os.fsync(f.fileno())
            if RECIPES.read_bytes() != original:
                raise RuntimeError('Recipes changed during preparation')
            os.replace(temp, RECIPES)
        finally:
            if temp is not None and temp.exists():
                temp.unlink()
    print('Three-position long header staged' if args.add else 'Candidate validated; use --add to stage')


if __name__ == '__main__':
    main()
