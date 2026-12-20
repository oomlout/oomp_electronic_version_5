"""Stage the reviewed JST PH 15-position side-entry header."""
import copy
import hashlib
from pathlib import Path
import yaml
from kicad_agents.display_render_resistor_queue import ROOT
from kicad_agents.display_render_generic_led_0201_queue import PART as PILOT

PART = 'electronic_connector_jst_ph_2_mm_pitch_through_hole_right_angle_15_pin_jst_s15b_ph_k_s'
MODEL = 'Connector_JST.3dshapes/JST_PH_S15B-PH-K_1x15_P2.00mm_Horizontal.step'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_JST_PH_SIDE_ENTRY_12_16_RESEARCH.md')


def prepare(recipes):
    record = yaml.safe_load((ROOT / 'parts_source' / PART / 'working.yaml').read_text(encoding='utf8'))
    drawing = ROOT / 'parts' / PART / 'data/datasheet.pdf'
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != 'S15B-PH-K-S'
        or (record.get('kicad') or {}).get('machine_solder') != 'Connector_JST:JST_PH_S15B-PH-K_1x15_P2.00mm_Horizontal'
        or hashlib.sha256(drawing.read_bytes()).hexdigest() != '447624f4f2f7d37c58c1eaa7ee314ad757fe7aff48f6186491ef6f69fbc00b96'):
        raise ValueError('JST identity, footprint or drawing changed')
    recipe = copy.deepcopy(recipes[PILOT])
    recipe.update(family='connector', package='jst_ph_side_entry_15p', represented_manufacturer='JST', represented_mpn='S15B-PH-K-S')
    recipe['disable_bump_for'] = ['coating', 'termination']
    recipe['model'].update(relative_path=MODEL,
        source_url='https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/' + MODEL,
        copyright='2017 Rene Poeschl', sha256='6fcde59541bc37ce1cfacd6acca7da94338a78b8963949f57a85e40ff2e0f92f', expected_bounds_mm=[31.9, 7.6, 8.25],
        dimension_tolerance_mm=.015, required_roles=['coating', 'termination'],
        role_by_source_colour={'0.894,0.890,0.812': 'coating', '0.824,0.820,0.780': 'termination'})
    recipe['marking'] = {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
        'evidence': {'file': EVIDENCE.as_posix(), 'sha256': hashlib.sha256((ROOT / EVIDENCE).read_bytes()).hexdigest(),
                     'document': 'JST PH family drawing, page 3', 'source_record': f'parts_source/{PART}/working.yaml'},
        'appearance_status': 'Unmarked illustration; production mould marks are not reproduced.'}
    recipe['appearance_status'] = ('KiCad generic side-entry JST PH 15-position model with natural-white housing and tin-coloured contacts. '
        'Drawing body height is 4.8 mm; the model measures 4.85 mm. Colours and fine mould details are illustrative.')
    return recipe
