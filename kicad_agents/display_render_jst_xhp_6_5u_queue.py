"""Prepare the drawing-based XHP-6(5.0)-U housing for a reviewed studio render."""
import json
import os
from pathlib import Path
import tempfile
import yaml
from kicad_agents.display_render import ROOT, RECIPES, digest

PART = 'electronic_connector_jst_xh_5_mm_pitch_housing_6_pin_white_plugged_cavities_jst_xhp_6_5_0_u'
MODEL = 'kicad_agents/display_model_xh_housing.py'
STEP = f'parts_source/{PART}/model_3d.step'
STEP_SHA = '597fa29a07c3f59a4d355c9620232e01161f6c49299f845f8ad685ab092b28cf'
DRAWING_SHA = '9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_JST_XH_HOUSING_SPECIAL_REVIEW.md'


def prepare(recipes):
    source = ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    provenance = yaml.safe_load((source / 'model_3d_source.yaml').read_bytes())
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != 'XHP-6(5.0)-U'
        or record.get('dimensions_mm') != {'length': 29.8, 'width': 7.75, 'height': 5.7}
        or provenance.get('mpn') != 'XHP-6(5.0)-U' or provenance.get('positions') != 6 or provenance.get('pitch_mm') != 5
        or record.get('connector_details', {}).get('filled_cavities') != '5 resin-filled positions on the 2.5 mm moulding grid'
        or provenance.get('drawing_sha256') != DRAWING_SHA
        or digest(ROOT / STEP) != STEP_SHA
        or digest(ROOT / 'parts' / PART / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('Housing identity, drawing or source geometry changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': 'jst_xhp_housing_6_5u',
        'represented_manufacturer': 'JST', 'represented_mpn': 'XHP-6(5.0)-U',
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'Existing drawing-based OOMP reference and display adapter',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [29.8, 7.75, 5.7], 'dimension_tolerance_mm': .02,
                  'required_roles': ['coating']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'JST XH drawing page 4 and existing reference-model review',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'Unmarked illustration; mould marks are not reproduced.'},
        'disable_bump_for': ['coating'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Drawing-based XHP-6(5.0)-U housing reference with illustrative natural-white PA 6. '
                              'Six active openings at 5 mm pitch, with five intermediate positions filled. Cavities, taper and retention geometry are simplified; not manufacturer CAD. Display only.')}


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
    recipes[PART] = recipe
    if args.add:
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
    print('XHP-6(5.0)-U candidate staged' if args.add else 'XHP-6(5.0)-U candidate validated')


if __name__ == '__main__':
    main()
