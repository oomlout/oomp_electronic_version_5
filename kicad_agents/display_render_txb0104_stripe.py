"""Prototype TXB0104D's photographed pin-one stripe, for staged review only.

Stripe geometry and ink are illustrative; variable production codes are omitted.
The source STEP still supplies the body and leads. This adapter is not registered
with the catalogue intake, and its output requires inspection before publication.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from helper.three_d.kicad_step.step import load_coloured_step
from kicad_agents import display_render as renderer

PART = 'electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d'


def replace_index(groups, lower, upper):
    """Replace the KiCad dot with fine parallel strokes at the same package end."""
    dot = np.asarray(groups['pin_indicator']['vertices'], dtype=float)
    if dot.size == 0 or not np.all(np.isfinite(dot)):
        raise ValueError('Expected a finite KiCad pin indicator')
    if not (dot[:, 1].mean() > (lower[1] + upper[1]) / 2):
        raise ValueError('Unexpected KiCad pin-one end')
    z = float(upper[2]) + 0.0005
    # Approximate photo: four parallel narrow strokes centred across the body.
    # Their number and size are visual approximations, not manufacturer dimensions.
    vertices, normals, triangles = [], [], []
    for y in (3.08, 3.14, 3.20, 3.26):
        n = len(vertices)
        vertices.extend([(-0.85, y, z), (0.85, y, z),
                         (0.85, y + .018, z), (-0.85, y + .018, z)])
        normals.extend([(0, 0, 1)] * 4)
        triangles.extend([(n, n + 1, n + 2), (n, n + 2, n + 3)])
    result = dict(groups)
    result['pin_indicator'] = dict(vertices=vertices, normals=normals, triangles=triangles)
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
    manifest['model']['material_note'] = 'Pin-one stripe approximates the retained supplier photograph.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
