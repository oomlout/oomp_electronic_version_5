"""Render TMP102's pin-end stripe shown in TI's top-view diagram.

The diagram establishes the code and its relationship to the pin end, not
the stripe's physical finish or dimensions. Outputs are staged for review.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from helper.three_d.kicad_step.step import load_coloured_step
from kicad_agents import display_render as renderer

PART = 'electronic_ic_sensor_temperature_sot_563_texas_instruments_tmp102aidrlr'


def replace_index(groups, lower, upper):
    if set(groups) != {'coating', 'termination', 'pin_indicator'}:
        raise ValueError('Unexpected SOT-563 material roles')
    if not np.allclose(upper - lower, [1.6, 1.6, .63], atol=.015):
        raise ValueError('Unexpected source package dimensions')
    old = groups['pin_indicator']
    dot = np.asarray(old['vertices'], dtype=float)
    if not dot.size or not np.isfinite(dot).all() or dot[:, 1].mean() <= 0:
        raise ValueError('Unexpected source pin-one marker')
    out = dict(groups)
    body = dict(groups['coating'])
    count = len(body['vertices'])
    for key in ('vertices', 'normals'):
        body[key] = list(body[key]) + list(old[key])
    body['triangles'] = list(body['triangles']) + [tuple(count + i for i in tri) for tri in old['triangles']]
    out['coating'] = body
    z = float(upper[2]) + .0005
    out['pin_indicator'] = {
        'vertices': [(-.43, .63, z), (.43, .63, z), (.43, .665, z), (-.43, .665, z)],
        'normals': [(0, 0, 1)] * 4,
        'triangles': [(0, 1, 2), (0, 2, 3)],
    }
    return out


def load(path, model):
    groups, lower, upper, colours = load_coloured_step(path, model)
    return replace_index(groups, lower, upper), lower, upper, colours


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--recipes', type=Path)
    args = parser.parse_args()
    if args.recipes:
        renderer.RECIPES = args.recipes
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must stay in tmp/candidates')
    digest = renderer.digest(__file__)
    with patch.object(renderer, 'load_coloured_step', load):
        renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(__file__) != digest:
        raise RuntimeError('Adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = digest
    manifest['model']['material_note'] = 'Pin-end line follows TI p. 3; dimensions and finish illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + digest).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
