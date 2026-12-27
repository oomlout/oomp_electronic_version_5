"""Prototype BME680 studio adapter; not registered for catalogue use.

Finish and indicator size are illustrative; Bosch p. 45 specifies the S
product mark and its relationship to the vent and pin one.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from kicad_agents import display_model_bosch_bme680 as model
from kicad_agents import display_render as renderer

PART = 'electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme680'
MODEL = 'kicad_agents/display_model_bosch_bme680.py'


def materials(original):
    result = copy.deepcopy(original)
    rgb = lambda c: {'type': 'rgb', 'value': c}
    result['coating']['body'] = {'type': 'principled', 'base_color': rgb([.56, .59, .62]), 'metallic': 1., 'roughness': .30}
    result['coating']['ink'] = {'type': 'roughplastic', 'diffuse_reflectance': rgb([.025, .027, .029]), 'alpha': .4, 'int_ior': 1.48}
    result['ceramic'] = {'type': 'roughplastic', 'diffuse_reflectance': rgb([.04, .065, .025]), 'alpha': .35, 'int_ior': 1.48}
    result['termination'] = {'type': 'principled', 'base_color': rgb([.70, .51, .20]), 'metallic': 1., 'roughness': .28}
    result['pin_indicator'] = {'type': 'roughplastic', 'diffuse_reflectance': rgb([.006, .007, .008]), 'alpha': .4, 'int_ior': 1.48}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--recipes', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Unregistered prototype output must stay in tmp/candidates')
    if args.recipes:
        renderer.RECIPES = args.recipes
    model_file = renderer.ROOT / MODEL
    model_hash, adapter_hash = renderer.digest(model_file), renderer.digest(__file__)

    def locate(relative_path, model_root=None):
        if relative_path != MODEL or model_root is not None:
            raise ValueError('Only the reviewed procedural model is supported')
        return model_file

    def load(path, specification):
        if path != model_file or specification.get('sha256') != model_hash:
            raise ValueError('Procedural model changed')
        groups, lower, upper, counts = model.build()
        vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
        if (set(groups) != {'coating', 'ceramic', 'termination', 'pin_indicator'}
            or not np.allclose(vertices.min(axis=0), lower, atol=1e-6)
            or not np.allclose(vertices.max(axis=0), upper, atol=1e-6)
            or not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.001)):
            raise ValueError('Procedural model roles or bounds changed')
        return groups, lower, upper, counts

    import mitsuba as mi
    original_scene, original_load = renderer.render_scene, mi.load_dict

    def render_scene(*pos, **kw):
        captured = {}
        def load_scene(scene, *more, **extra):
            scene = scene.copy()
            old = {}
            for role in ('coating', 'ceramic', 'termination', 'pin_indicator'):
                shape = scene[role].copy()
                bsdf = shape['bsdf']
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
        renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, check=args.check, force=True)
    if args.check:
        return
    if renderer.digest(model_file) != model_hash or renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Model or adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['source_header'] = 'Procedural display-only geometry; see ' + MODEL
    manifest['model']['generator_sha256'] = model_hash
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + model_hash + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
