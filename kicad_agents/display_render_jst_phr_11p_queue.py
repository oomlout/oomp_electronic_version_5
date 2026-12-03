"""Prepare the drawing-based PHR-11 housing for a reviewed studio render."""
import json
import os
from pathlib import Path
import tempfile
import yaml
from kicad_agents.display_render import ROOT, RECIPES, digest

PART = 'electronic_connector_jst_ph_2_mm_pitch_housing_11_pin_white_jst_phr_11'
MODEL = 'kicad_agents/display_model_ph_housing.py'
STEP = f'parts_source/{PART}/model_3d.step'
STEP_SHA = '1f6055aeb1fd9e61cfb2d6578d38fa78311e759590bf3861d2b850bd4d7663be'
DRAWING_SHA = '447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_JST_PH_HOUSING_7_11_SOURCE_CHECK.md'


def prepare(recipes):
    source = ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    provenance = yaml.safe_load((source / 'model_3d_source.yaml').read_bytes())
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != 'PHR-11'
        or record.get('dimensions_mm') != {'length': 23.8, 'width': 6.85, 'height': 4.5}
        or provenance.get('mpn') != 'PHR-11' or provenance.get('positions') != 11 or provenance.get('pitch_mm') != 2
        or provenance.get('drawing_sha256') != DRAWING_SHA
        or digest(ROOT / STEP) != STEP_SHA
        or digest(ROOT / 'parts' / PART / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('Housing identity, drawing or source geometry changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': 'jst_phr_housing_11p',
        'represented_manufacturer': 'JST', 'represented_mpn': 'PHR-11',
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'Existing drawing-based OOMP reference and display adapter',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [23.8, 6.85, 4.5], 'dimension_tolerance_mm': .02,
                  'required_roles': ['coating']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'JST PH drawing page 3 and existing reference-model review',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'Unmarked illustration; mould marks are not reproduced.'},
        'disable_bump_for': ['coating'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Drawing-based PHR-11 housing reference with illustrative natural-white PA. '
                              'Cavities, taper and retention geometry are simplified; not manufacturer CAD. Display only.')}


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
    print('PHR-11 candidate staged' if args.add else 'PHR-11 candidate validated')


if __name__ == '__main__':
    main()
