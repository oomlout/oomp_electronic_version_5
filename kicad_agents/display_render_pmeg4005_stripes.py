"""Render PMEG4005EJ with photo-based stripe and lettering orientation.

Stripe width and finish are illustrative; output is staged before publication.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from helper.three_d.kicad_step.step import load_coloured_step
from kicad_agents import display_render as renderer

PART = 'electronic_diode_schottky_sod_323f_nexperia_pmeg4005ej_115'


def striped(groups, lower, upper):
    if set(groups) != {'coating', 'termination', 'pin_indicator'}:
        raise ValueError('Unexpected diode material roles')
    if not np.allclose(upper - lower, [2.5, 1.25, .73], atol=.015):
        raise ValueError('Unexpected package dimensions')
    old = groups['pin_indicator']
    points = np.asarray(old['vertices'], dtype=float)
    if not np.isfinite(points).all() or not (-.8 < points[:, 0].mean() < -.4):
        raise ValueError('Unexpected cathode position')
    # Fill the model's original inset bar with body material, then lay five
    # narrow lines on its top face. The image supports the line pattern;
    # their exact width, spacing and finish are not established by a drawing.
    out = dict(groups)
    body = dict(groups['coating'])
    count = len(body['vertices'])
    for key in ('vertices', 'normals'):
        body[key] = list(body[key]) + list(old[key])
    body['triangles'] = list(body['triangles']) + [tuple(count + i for i in tri) for tri in old['triangles']]
    out['coating'] = body
    z = float(points[:, 2].max()) + .0005
    vertices, normals, triangles = [], [], []
    for x in np.linspace(-.742, -.483, 5):
        n = len(vertices)
        vertices += [(x-.014, -.51, z), (x+.014, -.51, z), (x+.014, .51, z), (x-.014, .51, z)]
        normals += [(0, 0, 1)] * 4
        triangles += [(n, n+1, n+2), (n, n+2, n+3)]
    out['pin_indicator'] = {'vertices': vertices, 'normals': normals, 'triangles': triangles}
    return out


def load(path, specification):
    groups, lower, upper, colours = load_coloured_step(path, specification)
    return striped(groups, lower, upper), lower, upper, colours


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--recipes', type=Path)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must stay in tmp/candidates')
    if args.recipes:
        renderer.RECIPES = args.recipes
    digest = renderer.digest(__file__)
    with patch.object(renderer, 'load_coloured_step', load):
        renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(__file__) != digest:
        raise RuntimeError('Adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = digest
    manifest['model']['material_note'] = 'Five cathode lines follow supplier sample; thickness, spacing and finish are illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + digest).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
