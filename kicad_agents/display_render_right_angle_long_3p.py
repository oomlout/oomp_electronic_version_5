"""Rigidly orient the reviewed short-tail STEP as a long-tail header."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import numpy as np
from kicad_agents import display_render as renderer

source_load = renderer.load_coloured_step

def load(path, specification):
    if renderer.digest(renderer.__file__) != specification['source_renderer_sha256']:
        raise ValueError('Reviewed source renderer changed')
    if renderer.digest(path) != specification['sha256']:
        raise ValueError('Reviewed KiCad STEP changed')
    original = copy.deepcopy(specification)
    original['expected_bounds_mm'] = [10.36, 7.62, 5.54]
    groups, _, _, counts = source_load(path, original)
    for group in groups.values():
        for key in ('vertices', 'normals'):
            a = np.asarray(group[key], dtype=float)
            group[key] = np.column_stack((a[:, 2], a[:, 1], -a[:, 0])).tolist()
    all_vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    lower, upper = all_vertices.min(axis=0), all_vertices.max(axis=0)
    if not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.015, rtol=0):
        raise ValueError('Rotated header envelope differs from reviewed dimensions')
    housing = np.asarray(groups['coating']['vertices'])
    contacts = np.asarray(groups['termination']['vertices'])
    if not np.allclose([housing[:, 0].min() - contacts[:, 0].min(),
                        housing[:, 2].min() - contacts[:, 2].min()], [3., 6.], atol=.015, rtol=0):
        raise ValueError('Long and short header legs are not in their intended positions')
    return groups, lower, upper, counts

def main():
    from kicad_agents.display_render_right_angle_long_3p_queue import PART, prepare
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    recipes = json.loads(renderer.RECIPES.read_bytes())
    if recipes.get(PART) != prepare(recipes):
        raise ValueError('Recipe differs from reviewed candidate')
    adapter_hash = renderer.digest(__file__)
    renderer.load_coloured_step = load
    renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash:
        raise ValueError('Adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')

if __name__ == '__main__':
    main()
