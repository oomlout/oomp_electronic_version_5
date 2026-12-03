"""Prepare the drawing-based M20-1061000 housing for a reviewed studio render."""
import json
import os
from pathlib import Path
import tempfile
import yaml
from kicad_agents.display_render import ROOT, RECIPES, digest

PART = 'electronic_connector_header_2_54_mm_pitch_housing_10_pin_black_harwin_m20_1061000'
MODEL = 'kicad_agents/display_model_harwin_housing.py'
STEP = f'parts_source/{PART}/model_3d.step'
STEP_SHA = '34d4508767c06400fa22d59eff96e287250c5ea10df8999857d1cbf61affdc17'
DRAWING_SHA = '9c3ea7005b5b710f73cac545866fd7e37c26005aa1e26b5f7b511fdc16104c9b'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_HARWIN_M20_HOUSING_6_10_SOURCE_CHECK.md'


def prepare(recipes):
    source = ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    provenance = yaml.safe_load((source / 'model_3d_source.yaml').read_bytes())
    if (record.get('manufacturer') != 'Harwin' or record.get('part_number_manufacturer') != 'M20-1061000'
        or record.get('dimensions_mm') != {'length': 25.6, 'width': 14.0, 'height': 2.5}
        or provenance.get('mpn') != 'M20-1061000' or provenance.get('positions') != 10 or provenance.get('pitch_mm') != 2.54
        or provenance.get('drawing_sha256') != DRAWING_SHA
        or digest(ROOT / STEP) != STEP_SHA
        or digest(ROOT / 'parts' / PART / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('Housing identity, drawing or source geometry changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': 'harwin_m20_106_housing_10p',
        'represented_manufacturer': 'Harwin', 'represented_mpn': 'M20-1061000',
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'Existing drawing-based OOMP reference and display adapter',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [25.6, 14.0, 2.5], 'dimension_tolerance_mm': .02,
                  'required_roles': ['coating']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'Harwin M20-106XX00 drawing and existing reference-model review',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'Unmarked illustration; mould marks are not reproduced.'},
        'disable_bump_for': ['coating'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Drawing-based M20-1061000 housing reference with illustrative black PPE+PS. '
                              'Cavities, taper and retention geometry are simplified; side retention and pin-one marks are omitted. Not manufacturer CAD. Display only.')}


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
    print('M20-1061000 candidate staged' if args.add else 'M20-1061000 candidate validated')


if __name__ == '__main__':
    main()
