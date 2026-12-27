"""Staged LM66200DRLR top stripe for comparison with the retained sample.

The photo shows a stripe and a small dot at the same end of the upright code.
Stripe dimensions, finish and the dot's three-dimensional shape are illustrative.
This adapter is not registered with intake; inspect both views before publication.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from helper.three_d.kicad_step.step import load_coloured_step
from kicad_agents import display_render as renderer

PART = 'electronic_ic_power_management_dual_ideal_diode_sot_583_8_texas_instruments_lm66200drlr'


def add_stripe(groups, lower, upper):
    dot = np.asarray(groups['pin_indicator']['vertices'], dtype=float)
    body = np.asarray(groups['coating']['vertices'], dtype=float)
    if not dot.size or not body.size or not np.isfinite(dot).all() or not np.isfinite(body).all():
        raise ValueError('Expected finite body and pin-one indicator geometry')
    if dot[:, 1].mean() <= (lower[1] + upper[1]) / 2:
        raise ValueError('Unexpected KiCad pin-one end')
    # The dot sits near one end of the photographed stripe. Exact dimensions
    # and ink are unknown, so the stroke is deliberately a qualified estimate.
    z = float(body[:, 2].max()) + 0.0005
    shape = dict(groups['pin_indicator'])
    vertices = list(shape['vertices'])
    normals = list(shape['normals'])
    triangles = list(shape['triangles'])
    n = len(vertices)
    vertices.extend([(-.22, .80, z), (.42, .80, z), (.42, .825, z), (-.22, .825, z)])
    normals.extend([(0, 0, 1)] * 4)
    triangles.extend([(n, n + 1, n + 2), (n, n + 2, n + 3)])
    shape.update(vertices=vertices, normals=normals, triangles=triangles)
    return {**groups, 'pin_indicator': shape}


def load(path, model):
    groups, lower, upper, colours = load_coloured_step(path, model)
    return add_stripe(groups, lower, upper), lower, upper, colours


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    adapter_hash = renderer.digest(__file__)
    with patch.object(renderer, 'load_coloured_step', load):
        renderer.generate(PART, output=args.output, pixels=args.pixels,
                          samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Package adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['material_note'] = 'Stripe approximates the retained exact-order supplier sample.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
