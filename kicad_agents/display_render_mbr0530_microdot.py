"""Render MBR0530T1G with its cathode band and documented Pb-free dot.

The manufacturer permits either of two dot positions. This illustration uses
its upper-right position and omits the variable date code. Dot size and ink
are illustrative. The adapter is display-only and is not fabrication CAD.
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

PART = 'electronic_diode_schottky_sod_123_onsemi_mbr0530t1g'


def add_microdot(groups, lower, upper):
    if set(groups) != {'coating', 'termination', 'pin_indicator'}:
        raise ValueError('Unexpected diode material roles')
    band = np.asarray(groups['pin_indicator']['vertices'], dtype=float)
    body = np.asarray(groups['coating']['vertices'], dtype=float)
    if not band.size or not body.size or not np.isfinite(band).all() or not np.isfinite(body).all():
        raise ValueError('Expected finite body and cathode-band geometry')
    if band[:, 0].mean() >= 0 or not np.allclose(upper - lower, [3.8, 1.6, 1.26], atol=.015):
        raise ValueError('Unexpected SOD-123 dimensions or cathode orientation')
    z = float(body[:, 2].max()) + .0005
    vertices = [(0.90, .26, z)]
    for i in range(24):
        angle = 2 * math.pi * i / 24
        vertices.append((.90 + .045 * math.cos(angle), .26 + .045 * math.sin(angle), z))
    triangles = [(0, i + 1, (i + 1) % 24 + 1) for i in range(24)]
    result = dict(groups)
    indicator = dict(groups['pin_indicator'])
    offset = len(indicator['vertices'])
    indicator['vertices'] = list(indicator['vertices']) + vertices
    indicator['normals'] = list(indicator['normals']) + [(0, 0, 1)] * len(vertices)
    indicator['triangles'] = list(indicator['triangles']) + [tuple(offset + j for j in tri) for tri in triangles]
    result['pin_indicator'] = indicator
    return result


def load(path, specification):
    groups, lower, upper, colours = load_coloured_step(path, specification)
    return add_microdot(groups, lower, upper), lower, upper, colours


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
        raise ValueError('Specialist staging output must stay in tmp/candidates')
    adapter_hash = renderer.digest(__file__)
    with patch.object(renderer, 'load_coloured_step', load):
        renderer.generate(PART, output=args.output, pixels=args.pixels,
                          samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Package adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['material_note'] = 'Pb-free microdot is shown in one of the permitted datasheet positions; dot size and ink are illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
