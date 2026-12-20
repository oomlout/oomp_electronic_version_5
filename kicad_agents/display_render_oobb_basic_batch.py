"""Guarded recipes for five drawing-checked OOBB header arrangements."""
import json
import os
from pathlib import Path
import tempfile

import yaml
from kicad_agents.display_render import ROOT, RECIPES, digest

MODEL = 'kicad_agents/display_model_long_header.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_HEADER_OOBB_BASIC_SOURCE_CHECK.md'
DRAWING_SHA = '68ed67cc43fa488827e50a944b13b6c45f0f91fb9fdbbd92586e278e0bf2869c'
PARTS = {
    'basic': ('basic_6_position_3_contact', 6, [3, 4, 5], '8042230a28e6412be6e041ca73efd39c32726e9496ea9b81b40dfd57ac47795d'),
    'i2c': ('i2c_7_position_4_contact', 7, [3, 4, 5, 6], 'b1377d0c737b90ca3c2d59f1ff62a5630c70962e11cb5f29e4d54261fabd84cc'),
    'motor': ('motor_4_position_2_contact', 4, [2, 3], '841c7d69a118593a93ef430a726c8df192bc7d9099cce2377486000864721ba3'),
    'stepper': ('motor_stepper_6_position_4_contact', 6, [2, 3, 4, 5], '420ffc39e6e98e3364879bb53cfe815a3d4b2755bc419adf95edc6027f6b9b85'),
    'power': ('power_5_position_2_contact', 5, [3, 4], '6485fc223ea4589e1e24d647f2a93ff1a9da3c23d34604c3ff95051a61f59730'),
}


def part_id(key):
    suffix, _, _, _ = PARTS[key]
    return 'electronic_connector_header_oobb_2_54_mm_pitch_' + suffix


def prepare_for(key, recipes):
    suffix, n, retained, step_hash = PARTS[key]
    part = part_id(key)
    source = ROOT / 'parts_source' / part
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    geometry = json.loads((source / 'model_3d_source.json').read_bytes())
    removed = [i for i in range(1, n + 1) if i not in retained]
    length = round(2.54 * n, 2)
    if (record.get('manufacturer') is not None or record.get('part_number_manufacturer') is not None
        or record.get('dimensions_mm') != {'height': 2.5, 'length': length, 'width': 15.0}
        or record.get('retained_pin_positions') != retained or record.get('removed_pin_positions') != removed
        or record.get('connector_details', {}).get('positions') != n
        or record.get('connector_details', {}).get('contacts') != len(retained)
        or record.get('connector_details', {}).get('removed') != removed
        or geometry.get('positions') != n or geometry.get('retained') != retained
        or geometry.get('removed') != removed or geometry.get('datasheet_sha256') != DRAWING_SHA
        or digest(source / 'model_3d.step') != step_hash
        or digest(ROOT / 'parts' / part / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('OOBB identity, contact map, source geometry or drawing changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': f'oobb_header_2_54_{key}',
        'represented_manufacturer': 'Generic', 'represented_mpn': 'Unspecified',
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'Existing catalogue STEP and project display adapter',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [length, 2.5, 15.0], 'dimension_tolerance_mm': .02,
                  'required_roles': ['coating', 'termination'], 'batch_source_sha256': digest(__file__)},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'HOAUC reference drawing and OOBB source map review',
                                 'source_record': f'parts_source/{part}/working.yaml'},
                    'appearance_status': 'Unmarked generic illustration.'},
        'disable_bump_for': ['coating', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': (f'Existing drawing-based OOBB header with contacts at positions {retained}; '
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
