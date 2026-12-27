"""Stage the onsemi MMUN2133L marking diagram for visual review.

The lead-free dot is shown below the text in one permitted position in the
manufacturer's drawing. Its exact dimensions and ink are illustrative. This
prototype is not registered for catalogue publishing.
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

PART = 'electronic_transistor_sot_23_bipolar_pnp_bias_resistor_50_volt_100_milliamp_onsemi_mmun2133lt1g'


def replace_index(groups, lower, upper):
    dot = np.asarray(groups['pin_indicator']['vertices'], dtype=float)
    body = np.asarray(groups['coating']['vertices'], dtype=float)
    if not dot.size or not body.size or not np.isfinite(dot).all() or not np.isfinite(body).all():
        raise ValueError('Expected finite body and pin-one indicator geometry')
    if dot[:, 1].mean() <= (lower[1] + upper[1]) / 2 or dot[:, 0].mean() >= 0:
        raise ValueError('Unexpected KiCad SOT-23 orientation')
    # At the reviewed 270-degree text rotation, -X is below upright text.
    # The drawing permits the Pb-free dot below its centre or at upper right.
    z = float(body[:, 2].max()) + .0005
    vertices = [(-.48, 0, z)]
    for i in range(24):
        angle = 2 * math.pi * i / 24
        vertices.append((-.48 + .045 * math.cos(angle), .045 * math.sin(angle), z))
    triangles = [(0, i + 1, (i + 1) % 24 + 1) for i in range(24)]
    result = dict(groups)
    # The KiCad index is a separate surface filling an opening in the body.
    # Keep its geometry, but merge it into the body material so that removing
    # the old pale index does not leave a visible hole.
    coating = dict(groups['coating'])
    old_index = groups['pin_indicator']
    offset = len(coating['vertices'])
    coating['vertices'] = list(coating['vertices']) + list(old_index['vertices'])
    coating['normals'] = list(coating['normals']) + list(old_index['normals'])
    coating['triangles'] = list(coating['triangles']) + [
        tuple(offset + i for i in tri) for tri in old_index['triangles']]
    result['coating'] = coating
    result['pin_indicator'] = dict(vertices=vertices, normals=[(0, 0, 1)] * 25,
                                   triangles=triangles)
    return result


def load(path, model):
    groups, lower, upper, colours = load_coloured_step(path, model)
    return replace_index(groups, lower, upper), lower, upper, colours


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
    manifest['model']['material_note'] = 'Pb-free microdot placement follows manufacturer diagram; dimensions and ink are illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
