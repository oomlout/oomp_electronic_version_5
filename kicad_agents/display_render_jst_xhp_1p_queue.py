"""Prepare a separate drawing-based single-circuit JST XHP-1 render."""
import json
import os
import tempfile
from pathlib import Path

import yaml
from kicad_agents.display_render import ROOT, RECIPES, digest

PART = 'electronic_connector_jst_xh_2_5_mm_pitch_housing_1_pin_white_jst_xhp_1'
MODEL = 'kicad_agents/display_model_jst_xhp1.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_JST_XHP_1_RECONSTRUCTION.md'
DRAWING_SHA = '9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90'


def prepare(recipes):
    source = ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    provenance = yaml.safe_load((source / 'model_3d_source.yaml').read_bytes())
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != 'XHP-1'
            or record.get('dimensions_mm') != {'length': 4.8, 'width': 7.75, 'height': 5.7}
            or provenance.get('mpn') != 'XHP-1' or provenance.get('positions') != 1
            or provenance.get('drawing_sha256') != DRAWING_SHA
            or digest(source / 'datasheet.pdf') != DRAWING_SHA
            or digest(ROOT / 'parts' / PART / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('XHP-1 identity, source record or drawing changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': 'jst_xhp_housing_1p',
        'represented_manufacturer': 'JST', 'represented_mpn': 'XHP-1',
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'OOMP drawing-based procedural reconstruction',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [4.8, 7.75, 5.7], 'dimension_tolerance_mm': .03,
                  'required_roles': ['coating']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'JST XH drawing page 4 and XHP-1 reconstruction review',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'Unmarked illustration; mould marks are not reproduced.'},
        'disable_bump_for': ['coating'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Drawing-based XHP-1 single-circuit housing with illustrative natural-white PA 6. '
                              'The latch, cavity and edge details are simplified; not manufacturer CAD. Display only.')}


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--add', action='store_true')
    args = parser.parse_args()
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    recipe = prepare(recipes)
    if PART in recipes and recipes[PART] != recipe:
        raise ValueError('Existing recipe differs; preserve for review')
    if args.add:
        recipes[PART] = recipe
        temp = None
        try:
            with tempfile.NamedTemporaryFile(dir=RECIPES.parent, delete=False) as f:
                temp = Path(f.name)
                f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf8'))
                f.flush()
                os.fsync(f.fileno())
            if RECIPES.read_bytes() != original:
                raise RuntimeError('Recipes changed while staging')
            os.replace(temp, RECIPES)
        finally:
            if temp is not None and temp.exists():
                temp.unlink()
    print('XHP-1 candidate staged' if args.add else 'XHP-1 candidate validated')


if __name__ == '__main__':
    main()
