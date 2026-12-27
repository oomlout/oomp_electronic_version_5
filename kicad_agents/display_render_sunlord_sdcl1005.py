"""Staged Sunlord SDCL1005 <=10 nH illustration; not registered for intake.

Datasheet figure 1 shows two surface patches. Their finish, colour and precise
sizes are not specified; the patch sizes here are illustrative. The KiCad
0402 model supplies a dimensionally compatible nominal body and terminations.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from helper.three_d.kicad_step.step import load_coloured_step
from kicad_agents import display_render as renderer

PARTS = {
    'electronic_inductor_0402_8_2_nano_henry',
    'electronic_inductor_0402_2_7_nano_henry',
    'electronic_inductor_0402_3_3_nano_henry',
    'electronic_inductor_0402_6_8_nano_henry',
    'electronic_inductor_0402_4_7_nano_henry',
}
PART = 'electronic_inductor_0402_8_2_nano_henry'


def add_patches(groups, lower, upper):
    if 'pin_indicator' in groups or 'ceramic' not in groups:
        raise ValueError('Expected an unmodified two-material 0402 model')
    if not np.allclose(np.asarray(upper) - np.asarray(lower), [1., .5, .5], atol=.001):
        raise ValueError('Unexpected 0402 geometry')
    ceramic = np.asarray(groups['ceramic']['vertices'], dtype=float)
    if ceramic.size == 0 or not np.isfinite(ceramic).all():
        raise ValueError('Missing ceramic geometry')
    z = float(ceramic[:, 2].max()) + .0005
    # Approximate rectangles on the ceramic centre; the drawing gives no
    # dimensions or colour for these marks. The small gap is intentional.
    v = [(-.23, -.18, z), (-.015, -.18, z), (-.015, .18, z), (-.23, .18, z),
         (.015, -.18, z), (.23, -.18, z), (.23, .18, z), (.015, .18, z)]
    mark = {'vertices': v, 'normals': [(0, 0, 1)] * 8,
            'triangles': [(0, 1, 2), (0, 2, 3), (4, 5, 6), (4, 6, 7)]}
    return {**groups, 'pin_indicator': mark}


def load(path, model):
    groups, lower, upper, colours = load_coloured_step(path, model)
    return add_patches(groups, lower, upper), lower, upper, colours


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--part', default=PART, choices=sorted(PARTS))
    parser.add_argument('--output', required=True)
    parser.add_argument('--recipes', type=Path, required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Unregistered prototype output must stay in tmp/candidates')
    renderer.RECIPES = args.recipes
    adapter_hash = renderer.digest(__file__)
    import mitsuba as mi
    original_scene, original_load = renderer.render_scene, mi.load_dict

    def render_scene(*pos, **kw):
        selected = {}

        def load_scene(scene, *more, **extra):
            scene = scene.copy()
            shape = scene['pin_indicator'].copy()
            # A dark patch is chosen solely to make the datasheet's diagram
            # visible. No claim of an actual production colour is made.
            material = {'type': 'roughplastic',
                        'diffuse_reflectance': {'type': 'rgb', 'value': [.05, .05, .05]},
                        'alpha': .4, 'int_ior': 1.48}
            shape['bsdf'] = material
            scene['pin_indicator'] = shape
            selected.update(material)
            return original_load(scene, *more, **extra)

        with patch.object(mi, 'load_dict', load_scene):
            image, details = original_scene(*pos, **kw)
        details['materials']['pin_indicator'] = selected
        return image, details

    with patch.multiple(renderer, load_coloured_step=load, render_scene=render_scene):
        renderer.generate(args.part, output=args.output, pixels=args.pixels, samples=args.samples,
                          check=args.check, force=True)
    if args.check:
        return
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['material_note'] = 'Two top patches are diagram-based; their colour, finish and size are illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
