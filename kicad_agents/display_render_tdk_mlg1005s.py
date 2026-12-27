"""Render the TDK MLG1005S orientation mark for display use.

TDK's MLG1005S drawing p. 12 shows a top mark adjacent to one end and a
short continuation down the side. The colour, finish and dimensions of the
mark are not specified; the values below are illustrative.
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
    'electronic_inductor_0402_3_9_nano_henry',
    'electronic_inductor_0402_68_nano_henry',
    'electronic_inductor_0402_2_2_nano_henry',
}


def add_orientation_mark(groups, lower, upper):
    if 'pin_indicator' in groups or 'ceramic' not in groups:
        raise ValueError('Expected an unmodified two-material 0402 model')
    if not np.allclose(np.asarray(upper) - np.asarray(lower), [1., .5, .5], atol=.001):
        raise ValueError('Unexpected 0402 envelope')
    ceramic = np.asarray(groups['ceramic']['vertices'], dtype=float)
    if not ceramic.size or not np.isfinite(ceramic).all():
        raise ValueError('Missing or nonfinite ceramic geometry')
    z = float(ceramic[:, 2].max()) + .0005
    # Top rectangle and the visible side continuation. Approximate dimensions
    # and a dark material are chosen only to illustrate the source diagram.
    vertices = [(-.29, -.22, z), (-.07, -.22, z), (-.07, .22, z), (-.29, .22, z),
                (-.29, -.2305, .43), (-.07, -.2305, .43),
                (-.07, -.2305, .479), (-.29, -.2305, .479)]
    mark = {'vertices': vertices, 'normals': [(0, 0, 1)] * 4 + [(0, -1, 0)] * 4,
            'triangles': [(0, 1, 2), (0, 2, 3), (4, 5, 6), (4, 6, 7)]}
    return {**groups, 'pin_indicator': mark}


def load(path, model):
    groups, lower, upper, colours = load_coloured_step(path, model)
    return add_orientation_mark(groups, lower, upper), lower, upper, colours


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--part', required=True, choices=sorted(PARTS))
    parser.add_argument('--output', required=True)
    parser.add_argument('--recipes', type=Path, default=renderer.RECIPES)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Specialist staging output must stay in tmp/candidates')
    renderer.RECIPES = args.recipes
    adapter_hash = renderer.digest(__file__)
    import mitsuba as mi
    original_scene, original_load = renderer.render_scene, mi.load_dict

    def render_scene(*pos, **kw):
        selected = {}

        def load_scene(scene, *more, **extra):
            scene = scene.copy()
            shape = scene['pin_indicator'].copy()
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
    manifest['model']['material_note'] = 'Orientation mark shape, colour, finish and size are illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
