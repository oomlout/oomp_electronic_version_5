"""Stage LM66200DRLR with the sample's stripe and a flat pin-one dot.

The retained sample supports both features; their size and finish are estimates.
The adapter is staging-only until both full views have been reviewed.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
from unittest.mock import patch

import numpy as np
from helper.three_d.kicad_step.step import load_coloured_step
from kicad_agents import display_render as renderer
from kicad_agents import display_render_lm66200_stripe as stripe

PART = stripe.PART
STRIPE_SHA256 = 'eeec8faba34464cc42452f99e405d51edf0ec6e1328f93e3ba8ff86b0084216f'


def load(path, model):
    if renderer.digest(stripe.__file__) != STRIPE_SHA256:
        raise ValueError('Stripe source changed')
    source_model = dict(model)
    source_model['expected_bounds_mm'] = [1.6, 2.1, .695]
    groups, lower, upper, colours = load_coloured_step(path, source_model)
    dot = np.asarray(groups['pin_indicator']['vertices'], dtype=float)
    body = np.asarray(groups['coating']['vertices'], dtype=float)
    if not len(dot) or not len(body) or not np.isfinite(dot).all():
        raise ValueError('Missing index or body')
    center = (dot[:, :2].min(axis=0) + dot[:, :2].max(axis=0)) / 2
    radius = float((dot[:, :2].max(axis=0) - dot[:, :2].min(axis=0)).min() / 2)
    if not .04 < radius < .06:
        raise ValueError('Unexpected index radius')
    z = float(body[:, 2].max()) + .0005
    vertices = [(float(center[0]), float(center[1]), z)]
    vertices += [(float(center[0] + radius * math.cos(2 * math.pi * i / 32)),
                  float(center[1] + radius * math.sin(2 * math.pi * i / 32)), z) for i in range(32)]
    triangles = [(0, i + 1, (i + 1) % 32 + 1) for i in range(32)]
    groups = dict(groups)
    groups['pin_indicator'] = dict(vertices=vertices, normals=[(0, 0, 1)] * len(vertices), triangles=triangles)
    groups = stripe.add_stripe(groups, lower, upper)
    all_vertices = np.concatenate([np.asarray(g['vertices'], dtype=float) for g in groups.values()])
    return groups, all_vertices.min(axis=0), all_vertices.max(axis=0), colours


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--recipes', type=Path, required=True)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must remain staged')
    renderer.RECIPES = args.recipes
    adapter_hash = renderer.digest(__file__)
    with patch.object(renderer, 'load_coloured_step', load):
        renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash or renderer.digest(stripe.__file__) != STRIPE_SHA256:
        raise RuntimeError('Adapter source changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['stripe_source_sha256'] = STRIPE_SHA256
    manifest['model']['material_note'] = 'Flat dot and stripe approximate retained supplier sample.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash + STRIPE_SHA256).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
