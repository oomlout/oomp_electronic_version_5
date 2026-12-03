"""Stage the reviewed JST SH 4-position top-entry header."""
import copy
import hashlib
from pathlib import Path
import yaml
from kicad_agents.display_render_resistor_queue import ROOT
from kicad_agents.display_render_generic_led_0201_queue import PART as PILOT

PART = 'electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_black_jst_bm04b_srss_tb'
MODEL = 'Connector_JST.3dshapes/JST_SH_BM04B-SRSS-TB_1x04-1MP_P1.00mm_Vertical.step'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_JST_SH_QWIIC_BLACK_RESEARCH.md')


def prepare(recipes):
    record = yaml.safe_load((ROOT / 'parts_source' / PART / 'working.yaml').read_text(encoding='utf8'))
    drawing = ROOT / 'parts' / PART / 'data/datasheet.pdf'
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != 'BM04B-SRSS-TB'
        or (record.get('kicad') or {}).get('machine_solder') != 'Connector_JST:JST_SH_BM04B-SRSS-TB_1x04-1MP_P1.00mm_Vertical'
        or hashlib.sha256(drawing.read_bytes()).hexdigest() != 'ea3071ca5ee5a6069eba534fa39a10f34c9fb742ee42135a69ab4156bfa0f5de'):
        raise ValueError('JST identity, footprint or drawing changed')
    recipe = copy.deepcopy(recipes[PILOT])
    recipe.update(family='connector', package='jst_sh_qwiic_black_top_entry_4p', represented_manufacturer='JST', represented_mpn='BM04B-SRSS-TB')
    recipe['disable_bump_for'] = ['coating', 'termination']
    recipe['model'].update(relative_path=MODEL,
        source_url='https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/' + MODEL,
        copyright='2025 KiCad', sha256='8980de73cbad53eb5e794fa02d776853bd9e12958c401f80c4b4c723ec196b98', expected_bounds_mm=[6.0, 3.6, 4.32],
        dimension_tolerance_mm=.015, required_roles=['coating', 'termination'],
        role_by_source_colour={'0.895,0.891,0.813': 'coating', '0.824,0.820,0.781': 'termination'})
    recipe['marking'] = {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
        'evidence': {'file': EVIDENCE.as_posix(), 'sha256': hashlib.sha256((ROOT / EVIDENCE).read_bytes()).hexdigest(),
                     'document': 'SparkFun PRT-16766 product page and JST SH family drawing, page 3', 'source_record': f'parts_source/{PART}/working.yaml'},
        'appearance_status': 'Unmarked illustration; production mould marks are not reproduced.'}
    recipe['appearance_status'] = ('KiCad top-entry JST SH 4-position model representing SparkFun PRT-16766, a custom black housing variant with tin-coloured contacts. '
        'Housing height and depth match the drawing; stand-off differs by 0.02 mm. Black colour and fine mould details are illustrative.')
    return recipe
