"""Stage the generic 2x3 through-hole header illustration."""
import argparse
import copy
import hashlib
import json
import os
import tempfile
from pathlib import Path

import yaml
from kicad_agents.display_render import ROOT, RECIPES
from kicad_agents.display_render_generic_led_0201_queue import PART as PILOT

PART = 'electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin'
MODEL = 'Connector_PinHeader_2.54mm.3dshapes/PinHeader_2x03_P2.54mm_Vertical.step'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_GENERIC_DUAL_ROW_6_RESEARCH.md')


def prepare(recipes):
    record = yaml.safe_load((ROOT / 'parts_source' / PART / 'working.yaml').read_bytes())
    if (record.get('manufacturer') or record.get('part_number_manufacturer')
        or record.get('dimensions_mm') != {'length': 5.08, 'width': 7.62}
        or (record.get('kicad') or {}).get('machine_solder') != 'Connector_PinHeader_2.54mm:PinHeader_2x03_P2.54mm_Vertical'):
        raise ValueError('Generic dual-row header identity, dimensions or footprint changed')
    recipe = copy.deepcopy(recipes[PILOT])
    recipe.update(family='connector', package='2_54_mm_dual_row_pin_header_2x03',
                  represented_manufacturer='Unspecified', represented_mpn='generic 2x3 header')
    recipe['disable_bump_for'] = ['coating', 'termination']
    recipe['model'].update(relative_path=MODEL,
        source_url='https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/' + MODEL,
        copyright='2017 kicad StepUp', sha256='30c87dd7aa515b02055124826d8c4054084971d49d819c644cd6b21295ac52c8',
        expected_bounds_mm=[5.08, 7.62, 11.54], dimension_tolerance_mm=.015,
        required_roles=['coating', 'termination'],
        role_by_source_colour={'0.148,0.145,0.145': 'coating', '0.859,0.738,0.496': 'termination'})
    recipe['marking'] = {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
        'evidence': {'file': EVIDENCE.as_posix(), 'sha256': hashlib.sha256((ROOT / EVIDENCE).read_bytes()).hexdigest(),
                     'document': 'Generic 2x3 header source and KiCad model review',
                     'source_record': f'parts_source/{PART}/working.yaml'},
        'appearance_status': 'Unmarked generic illustration; actual production markings are unknown.'}
    recipe['appearance_status'] = ('Generic KiCad 2x3 header with black housing and illustrative silver-coloured contacts. '
        'Model outline matches the recorded footprint; 11.54 mm overall height includes pins. '
        'Actual manufacturer, finish and mould details are unspecified. Display only; not manufacturer CAD.')
    return recipe


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--add', action='store_true')
    args = parser.parse_args()
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    recipe = prepare(recipes)
    if PART in recipes and recipes[PART] != recipe:
        raise ValueError('Existing recipe differs; preserve it')
    if args.add and PART not in recipes:
        recipes[PART] = recipe
        with tempfile.NamedTemporaryFile(dir=RECIPES.parent, delete=False) as f:
            temp = Path(f.name)
            f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf8'))
            f.flush()
            os.fsync(f.fileno())
        try:
            if RECIPES.read_bytes() != original:
                raise RuntimeError('Recipes changed while staging')
            os.replace(temp, RECIPES)
        finally:
            if temp.exists():
                temp.unlink()
    print('Generic 2x3 header candidate validated' + (' and staged' if args.add else ''))


if __name__ == '__main__':
    main()
