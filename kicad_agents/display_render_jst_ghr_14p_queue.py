"""Prepare the drawing-based GHR-14V-S housing for a reviewed studio render."""
import json
import os
from pathlib import Path
import tempfile
import yaml
from kicad_agents.display_render import ROOT, RECIPES, digest

PART = 'electronic_connector_jst_gh_1_25_mm_pitch_housing_14_pin_white_jst_ghr_14v_s'
MODEL = 'kicad_agents/display_model_gh_housing.py'
STEP = f'parts_source/{PART}/model_3d.step'
STEP_SHA = '5a424cb77a3ad5bdd7d59574385222b2d4605f2b5141fc5bf09b2fc3b204be3d'
DRAWING_SHA = 'b1dcb317b6b9a4fbbedd2dbf42c64c95306a252d23de8933b85fcf161240b722'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_JST_GH_HOUSING_12_15_REVIEW.md'


def prepare(recipes):
    source = ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    provenance = yaml.safe_load((source / 'model_3d_source.yaml').read_bytes())
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != 'GHR-14V-S'
        or record.get('dimensions_mm') != {'length': 18.75, 'width': 5.7, 'height': 4.15}
        or provenance.get('mpn') != 'GHR-14V-S' or provenance.get('positions') != 14 or provenance.get('pitch_mm') != 1.25
        or provenance.get('drawing_sha256') != DRAWING_SHA
        or digest(ROOT / STEP) != STEP_SHA
        or digest(ROOT / 'parts' / PART / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('Housing identity, drawing or source geometry changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': 'jst_ghr_housing_14p',
        'represented_manufacturer': 'JST', 'represented_mpn': 'GHR-14V-S',
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'Existing drawing-based OOMP reference and display adapter',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [18.75, 5.7, 4.15], 'dimension_tolerance_mm': .02,
                  'required_roles': ['coating']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'JST GH drawing page 3 and existing reference-model review',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'Unmarked illustration; mould marks are not reproduced.'},
        'disable_bump_for': ['coating'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Drawing-based GHR-14V-S housing reference with illustrative natural-white PBT. '
                              'Cavities, taper and the positive latch are simplified; not manufacturer CAD. Display only.')}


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
    print('GHR-14V-S candidate staged' if args.add else 'GHR-14V-S candidate validated')


if __name__ == '__main__':
    main()
