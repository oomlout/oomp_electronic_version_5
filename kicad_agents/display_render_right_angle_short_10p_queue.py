"""Stage the generic 10-position right-angle header with short board tails."""
import copy
import hashlib
import json
import os
from pathlib import Path
import tempfile
import yaml
from kicad_agents.display_render import ROOT, RECIPES
from kicad_agents.display_render_generic_led_0201_queue import PART as PILOT

PART = 'electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_10_pin'
MODEL = 'Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x10_P2.54mm_Horizontal.step'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_RIGHT_ANGLE_SHORT_HEADER_10_RESEARCH.md')

def prepare(recipes):
    source = ROOT / 'parts_source' / PART / 'working.yaml'
    record = yaml.safe_load(source.read_bytes())
    geometry = record['header_dimensions_mm']
    if ((record.get('kicad') or {}).get('machine_solder') != 'Connector_PinHeader_2.54mm:PinHeader_1x10_P2.54mm_Horizontal'
        or record.get('dimensions_mm') != {'length': 2.54, 'width': 25.4}
        or any(geometry.get(k) != v for k, v in {'pin_pitch': 2.54, 'pin_length_tail': 3.0, 'pin_length_post': 6.0, 'pin_square': .64}.items())):
        raise ValueError('Right-angle header source dimensions or footprint changed')
    recipe = copy.deepcopy(recipes[PILOT])
    recipe.update(family='connector', package='right_angle_short_tail_2_54_10p', represented_manufacturer='Unspecified', represented_mpn='generic 1x10 header')
    recipe['disable_bump_for'] = ['coating', 'termination']
    recipe['model'].update(relative_path=MODEL, source_url='https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/' + MODEL,
        copyright='2017 kicad StepUp', sha256='8d6ad536313c939ae3f499e3e2850f5f3cd8e68ac923b3ca69ba1bfb079f72f4',
        expected_bounds_mm=[10.36,25.4,5.54], dimension_tolerance_mm=.015, required_roles=['coating','termination'],
        role_by_source_colour={'0.148,0.145,0.145':'coating', '0.859,0.738,0.496':'termination'})
    recipe['marking'] = {'policy':'unmarked_illustration', 'text':'', 'font_file':'arialbd.ttf',
        'evidence':{'file':EVIDENCE.as_posix(), 'sha256':hashlib.sha256((ROOT/EVIDENCE).read_bytes()).hexdigest(),
                    'document':'Generic right-angle short-tail header source and family reference', 'source_record':f'parts_source/{PART}/working.yaml'},
        'appearance_status':'Unmarked generic illustration; production markings are unknown.'}
    recipe['appearance_status'] = ('Generic ten-position KiCad right-angle header, short 3 mm board tails, 6 mm mating posts, '
        'black housing and illustrative silver-coloured contacts. Actual manufacturer and finish are unspecified. Display only.')
    return recipe

if __name__ == '__main__':
    original = RECIPES.read_bytes(); recipes = json.loads(original); recipe = prepare(recipes)
    if PART in recipes and recipes[PART] != recipe: raise ValueError('Existing recipe differs')
    recipes[PART] = recipe
    with tempfile.NamedTemporaryFile(dir=RECIPES.parent, delete=False) as f:
        temp = Path(f.name); f.write((json.dumps(recipes,ensure_ascii=False,indent=2)+'\n').encode()); f.flush(); os.fsync(f.fileno())
    try:
        if RECIPES.read_bytes() != original: raise RuntimeError('Recipes changed')
        os.replace(temp, RECIPES)
    finally:
        if temp.exists(): temp.unlink()
    print('Staged', PART)
