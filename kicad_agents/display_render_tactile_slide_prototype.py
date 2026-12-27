"""Staging-only display adapter for two dimensioned switches.

The family photographs do not settle exact-product surface markings. This
adapter is not registered for catalogue generation; do not publish its output
until those markings and both staged views have been reviewed.
"""
import argparse
import copy
import hashlib
import importlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np

from kicad_agents import display_render as renderer


MODELS = {
    'electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w': 'display_model_panasonic_evqq2',
    'electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl': 'display_model_ck_ayz0202',
}
ROLES = {'coating', 'ceramic', 'termination', 'pin_indicator'}


def materials(original):
    result = copy.deepcopy(original)
    rgb = lambda colour: {'type': 'rgb', 'value': colour}
    result['coating']['body'] = {'type': 'principled', 'base_color': rgb([.55, .57, .59]),
                                 'metallic': 1., 'roughness': .28}
    result['coating']['ink'] = {'type': 'roughplastic', 'diffuse_reflectance': rgb([.025, .025, .025]),
                                'alpha': .4, 'int_ior': 1.48}
    result['ceramic'] = {'type': 'roughplastic', 'diffuse_reflectance': rgb([.035, .035, .035]),
                         'alpha': .35, 'int_ior': 1.48}
    result['termination'] = {'type': 'principled', 'base_color': rgb([.70, .71, .72]),
                             'metallic': 1., 'roughness': .28}
    result['pin_indicator'] = {'type': 'roughplastic', 'diffuse_reflectance': rgb([.80, .79, .75]),
                               'alpha': .35, 'int_ior': 1.48}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=MODELS)
    parser.add_argument('--output', required=True)
    parser.add_argument('--recipes', type=Path, required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must stay in tmp/candidates')
    renderer.RECIPES = args.recipes
    model_name = MODELS[args.part]
    relative = 'kicad_agents/' + model_name + '.py'
    model_file = renderer.ROOT / relative
    model_hash, adapter_hash = renderer.digest(model_file), renderer.digest(__file__)
    model = importlib.import_module('kicad_agents.' + model_name)

    def locate(path, model_root=None):
        if path != relative or model_root is not None:
            raise ValueError('Unexpected switch model')
        return model_file

    def load(path, specification):
        if path != model_file or specification.get('sha256') != model_hash:
            raise ValueError('Switch model changed')
        groups, lower, upper, counts = model.build()
        vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
        if (set(groups) != ROLES or not np.allclose(vertices.min(axis=0), lower, atol=1e-6)
                or not np.allclose(vertices.max(axis=0), upper, atol=1e-6)
                or not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.001)):
            raise ValueError('Switch roles or bounds changed')
        return groups, lower, upper, counts

    import mitsuba as mi
    original_scene, original_load = renderer.render_scene, mi.load_dict

    def render_scene(*pos, **kw):
        captured = {}

        def load_scene(scene, *more, **extra):
            scene = scene.copy()
            old = {}
            for role in ROLES:
                bsdf = scene[role]['bsdf']
                old[role] = bsdf['material'] if bsdf.get('type') == 'bumpmap' else bsdf
            updated = materials(old)
            for role, material in updated.items():
                shape = scene[role].copy()
                bsdf = shape['bsdf'].copy()
                if bsdf.get('type') == 'bumpmap':
                    bsdf['material'] = material
                    shape['bsdf'] = bsdf
                else:
                    shape['bsdf'] = material
                scene[role] = shape
            captured.update(updated)
            return original_load(scene, *more, **extra)

        with patch.object(mi, 'load_dict', load_scene):
            image, details = original_scene(*pos, **kw)
        details['materials'].update(captured)
        return image, details

    with patch.multiple(renderer, locate_model=locate, load_coloured_step=load, render_scene=render_scene):
        renderer.generate(args.part, output=args.output, pixels=args.pixels, samples=args.samples,
                          check=args.check, force=True)
    if args.check:
        return
    if renderer.digest(model_file) != model_hash or renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Switch model or adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['source_header'] = 'Procedural display-only geometry; see ' + relative
    manifest['model']['generator_sha256'] = model_hash
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
