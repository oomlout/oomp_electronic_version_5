"""Stage the reviewed JST SH 15-position side-entry header."""
import copy
import hashlib
from pathlib import Path
import yaml
from kicad_agents.display_render_resistor_queue import ROOT
from kicad_agents.display_render_generic_led_0201_queue import PART as PILOT

PART = 'electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_15_pin_jst_sm15b_srss_tb'
MODEL = 'Connector_JST.3dshapes/JST_SH_SM15B-SRSS-TB_1x15-1MP_P1.00mm_Horizontal.step'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_JST_SH_SIDE_12_20_RESEARCH.md')


def prepare(recipes):
    record = yaml.safe_load((ROOT / 'parts_source' / PART / 'working.yaml').read_text(encoding='utf8'))
    drawing = ROOT / 'parts' / PART / 'data/datasheet.pdf'
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != 'SM15B-SRSS-TB'
        or (record.get('kicad') or {}).get('machine_solder') != 'Connector_JST:JST_SH_SM15B-SRSS-TB_1x15-1MP_P1.00mm_Horizontal'
        or hashlib.sha256(drawing.read_bytes()).hexdigest() != 'ea3071ca5ee5a6069eba534fa39a10f34c9fb742ee42135a69ab4156bfa0f5de'):
        raise ValueError('JST identity, footprint or drawing changed')
    recipe = copy.deepcopy(recipes[PILOT])
    recipe.update(family='connector', package='jst_sh_side_entry_15p', represented_manufacturer='JST', represented_mpn='SM15B-SRSS-TB')
    recipe['disable_bump_for'] = ['coating', 'termination']
    recipe['model'].update(relative_path=MODEL,
        source_url='https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/' + MODEL,
        copyright='2025 KiCad', sha256='4776a1264733a1c9e2230c990ad7d69e3d0b59e31b4e665d95070cd2d8bf8347', expected_bounds_mm=[17.0, 4.95, 2.96],
        dimension_tolerance_mm=.015, required_roles=['coating', 'termination'],
        role_by_source_colour={'0.895,0.891,0.813': 'coating', '0.824,0.820,0.781': 'termination'})
    recipe['marking'] = {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
        'evidence': {'file': EVIDENCE.as_posix(), 'sha256': hashlib.sha256((ROOT / EVIDENCE).read_bytes()).hexdigest(),
                     'document': 'JST SH family drawing, page 3', 'source_record': f'parts_source/{PART}/working.yaml'},
        'appearance_status': 'Unmarked illustration; production mould marks are not reproduced.'}
    recipe['appearance_status'] = ('KiCad generic side-entry JST SH 15-position model with natural-ivory housing and tin-coloured contacts. '
        'Housing height and depth match the drawing; stand-off differs by 0.01 mm. Colours and fine mould details are illustrative.')
    return recipe
