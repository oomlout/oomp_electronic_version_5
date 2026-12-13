"""Evidence-checked three-position generic long-tail header candidate."""
import copy
import hashlib
import math
from pathlib import Path
import yaml
from kicad_agents.display_render import ROOT, digest
from kicad_agents.display_render_right_angle_short_family import prepare_for

PART = 'electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_RIGHT_ANGLE_LONG_PILOT.md')

def prepare(recipes):
    record = yaml.safe_load((ROOT / 'parts_source' / PART / 'working.yaml').read_bytes())
    h = record['header_dimensions_mm']
    expected = {'pin_pitch': 2.54, 'pin_length_tail': 6., 'pin_length_post': 3.,
                'pin_square': .64, 'plastic_length': 7.62}
    if any(not math.isclose(h[k], v, abs_tol=.001) for k, v in expected.items()):
        raise ValueError('Long-tail header source dimensions changed')
    if record['kicad']['machine_solder'] != 'Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Horizontal':
        raise ValueError('Long-tail source footprint changed')
    recipe = copy.deepcopy(prepare_for(3, recipes))
    recipe.update(package='right_angle_long_tail_2_54_3p', represented_mpn='generic 1x3 header')
    recipe['model'].update(expected_bounds_mm=[5.54, 7.62, 10.36],
                           source_renderer_sha256=digest(ROOT / 'kicad_agents/display_render.py'))
    recipe['marking']['evidence'].update(file=EVIDENCE.as_posix(), sha256=digest(ROOT / EVIDENCE),
        document='Generic long-tail header mechanical reference and rotated KiCad model inspection',
        source_record=f'parts_source/{PART}/working.yaml')
    recipe['appearance_status'] = ('Generic 3-position right-angle header, 6 mm board tails and 3 mm mating posts. '
        'Black housing and silver-coloured contacts are illustrative; exact manufacturer and finish are unspecified. Display only.')
    return recipe
