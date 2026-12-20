"""Shared preparation and geometry checks for long-tail header candidates."""
import copy
import json
import math
from pathlib import Path
import numpy as np
import yaml
from kicad_agents import display_render as renderer
from kicad_agents.display_render_right_angle_short_family import prepare_for as short_recipe

SOURCE_LOAD = renderer.load_coloured_step
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_RIGHT_ANGLE_LONG_FAMILY.md')

def part_id(n):
    if n not in range(1, 41):
        raise ValueError('Unsupported position count')
    return f'electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_{n}_pin'

def prepare_for(n, recipes):
    part = part_id(n)
    record = yaml.safe_load((renderer.ROOT / 'parts_source' / part / 'working.yaml').read_bytes())
    h = record['header_dimensions_mm']
    expected = {'pin_pitch': 2.54, 'pin_length_tail': 6., 'pin_length_post': 3.,
                'pin_square': .64, 'plastic_length': 2.54 * n}
    if any(not math.isclose(h[k], v, abs_tol=.001) for k, v in expected.items()):
        raise ValueError('Long-tail source dimensions changed')
    if record['kicad']['machine_solder'] != f'Connector_PinHeader_2.54mm:PinHeader_1x{n:02d}_P2.54mm_Horizontal':
        raise ValueError('Long-tail source footprint changed')
    recipe = copy.deepcopy(short_recipe(n, recipes))
    recipe.update(package=f'right_angle_long_tail_2_54_{n}p', represented_mpn=f'generic 1x{n} header')
    recipe['model'].update(expected_bounds_mm=[5.54, round(2.54*n, 2), 10.36],
        source_renderer_sha256=renderer.digest(renderer.ROOT / 'kicad_agents/display_render.py'),
        long_family_sha256=renderer.digest(__file__))
    recipe['marking']['evidence'].update(file=EVIDENCE.as_posix(), sha256=renderer.digest(renderer.ROOT / EVIDENCE),
        document='Generic long-tail header family reference and rotated KiCad model inspection',
        source_record=f'parts_source/{part}/working.yaml')
    recipe['appearance_status'] = (f'Generic {n}-position right-angle header, 6 mm board tails and 3 mm mating posts. '
        'Black housing and silver-coloured contacts are illustrative; exact manufacturer and finish are unspecified. Display only.')
    return recipe

def load(path, specification):
    if renderer.digest(__file__) != specification['long_family_sha256']:
        raise ValueError('Reviewed long-tail geometry source changed')
    if renderer.digest(renderer.__file__) != specification['source_renderer_sha256']:
        raise ValueError('Reviewed source renderer changed')
    if renderer.digest(path) != specification['sha256']:
        raise ValueError('Reviewed KiCad STEP changed')
    original = copy.deepcopy(specification)
    original['expected_bounds_mm'] = [10.36, specification['expected_bounds_mm'][1], 5.54]
    groups, _, _, counts = SOURCE_LOAD(path, original)
    for group in groups.values():
        for key in ('vertices', 'normals'):
            a = np.asarray(group[key], dtype=float)
            group[key] = np.column_stack((a[:, 2], a[:, 1], -a[:, 0])).tolist()
    vertices = np.asarray([v for g in groups.values() for v in g['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper-lower, specification['expected_bounds_mm'], atol=.015, rtol=0):
        raise ValueError('Rotated header envelope differs')
    housing = np.asarray(groups['coating']['vertices'])
    contacts = np.asarray(groups['termination']['vertices'])
    legs = [housing[:, 0].min()-contacts[:, 0].min(), housing[:, 2].min()-contacts[:, 2].min()]
    if not np.allclose(legs, [3., 6.], atol=.015, rtol=0):
        raise ValueError('Header legs are not in their intended positions')
    return groups, lower, upper, counts
