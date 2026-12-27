"""Render the display-only Diodes X2-DFN2015-3 prototype in the shared studio.

This adapter is intentionally not registered with intake until the queue recipe,
provenance and both views have passed review. The geometry is illustrative and
is not suitable for fabrication.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from kicad_agents import display_model_diodes_x2_dfn2015_3 as model
from kicad_agents import display_render as renderer

PART = 'electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7'
MODEL = 'kicad_agents/display_model_diodes_x2_dfn2015_3.py'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--recipes', type=Path, help='Prototype recipe file; output is restricted to tmp/candidates')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.recipes and not args.check and not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype recipe output must stay in tmp/candidates')
    if args.recipes:
        renderer.RECIPES = args.recipes
    model_file = renderer.ROOT / MODEL
    model_hash = renderer.digest(model_file)
    adapter_hash = renderer.digest(__file__)

    def locate(relative_path, model_root=None):
        if relative_path != MODEL or model_root is not None:
            raise ValueError('Only the reviewed procedural model is supported')
        return model_file

    def load(path, specification):
        if path != model_file or specification.get('sha256') != model_hash:
            raise ValueError('Procedural model changed')
        groups, lower, upper, counts = model.build()
        vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
        if (set(groups) != {'coating', 'termination', 'pin_indicator'}
            or not np.allclose(vertices.min(axis=0), lower, atol=1e-6)
            or not np.allclose(vertices.max(axis=0), upper, atol=1e-6)
            or not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.001)):
            raise ValueError('Procedural model roles or bounds changed')
        return groups, lower, upper, counts

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, check=args.check, force=True)
    if args.check:
        return
    if renderer.digest(model_file) != model_hash or renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Procedural model or adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['source_header'] = 'Procedural display-only geometry; see ' + MODEL
    manifest['model']['generator_sha256'] = model_hash
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
