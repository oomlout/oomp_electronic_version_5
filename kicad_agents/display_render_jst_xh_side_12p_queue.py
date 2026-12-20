"""Stage the reviewed JST XH 12-position side-entry header."""
import copy
import hashlib
from pathlib import Path
import yaml
from kicad_agents.display_render_resistor_queue import ROOT
from kicad_agents.display_render_generic_led_0201_queue import PART as PILOT

PART = 'electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_12_pin_jst_s12b_xh_a'
MODEL = 'Connector_JST.3dshapes/JST_XH_S12B-XH-A_1x12_P2.50mm_Horizontal.step'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_JST_XH_SIDE_12_16_RESEARCH.md')


def prepare(recipes):
    record = yaml.safe_load((ROOT / 'parts_source' / PART / 'working.yaml').read_text(encoding='utf8'))
    drawing = ROOT / 'parts' / PART / 'data/datasheet.pdf'
    if (record.get('manufacturer') != 'JST' or record.get('part_number_manufacturer') != 'S12B-XH-A'
        or (record.get('kicad') or {}).get('machine_solder') != 'Connector_JST:JST_XH_S12B-XH-A_1x12_P2.50mm_Horizontal'
        or hashlib.sha256(drawing.read_bytes()).hexdigest() != '9426b136902f11900825077535e5c65032b7fbc31ffb59c5e9e1f463bb20fb90'):
        raise ValueError('JST identity, footprint or drawing changed')
    recipe = copy.deepcopy(recipes[PILOT])
    recipe.update(family='connector', package='jst_xh_side_entry_12p', represented_manufacturer='JST', represented_mpn='S12B-XH-A')
    recipe['disable_bump_for'] = ['coating', 'termination']
    recipe['model'].update(relative_path=MODEL,
        source_url='https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/' + MODEL,
        copyright='2019 Rene Poeschl', sha256='61fd7e4666ac3afaaaffecaab12c13bd1efc65b7261f8a2bea7f2b818d490297', expected_bounds_mm=[32.4, 11.5, 9.5],
        dimension_tolerance_mm=.015, required_roles=['coating', 'termination'],
        role_by_source_colour={'0.894,0.890,0.812': 'coating', '0.824,0.820,0.780': 'termination'})
    recipe['marking'] = {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
        'evidence': {'file': EVIDENCE.as_posix(), 'sha256': hashlib.sha256((ROOT / EVIDENCE).read_bytes()).hexdigest(),
                     'document': 'JST XH family drawing, page 5', 'source_record': f'parts_source/{PART}/working.yaml'},
        'appearance_status': 'Unmarked illustration; production mould marks are not reproduced.'}
    recipe['appearance_status'] = ('KiCad generic side-entry JST XH 12-position model with natural-white housing and tin-coloured contacts. '
        'Drawing datum and body profile need visual review; source dimensions reference an unrelated generic pin header. Colours and fine mould details are illustrative.')
    return recipe
