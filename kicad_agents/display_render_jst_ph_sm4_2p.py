"""Render the drawing-based JST PH two-position SMT display candidate."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from kicad_agents import display_model_jst_ph_sm4_top as geometry
from kicad_agents import display_render as renderer
from kicad_agents import display_render_jst_ph_sm4_2p_queue as queue


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    out = Path(args.output)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError('Existing output preserved')
    recipes = json.loads(renderer.RECIPES.read_bytes())
    if recipes.get(queue.PART) != queue.prepare(recipes):
        raise ValueError('Recipe differs from reviewed candidate')
    model_file = renderer.ROOT / queue.MODEL
    model_hash = renderer.digest(model_file)
    queue_hash = renderer.digest(queue.__file__)
    adapter_hash = renderer.digest(__file__)

    def locate(relative_path, model_root=None):
        if relative_path != queue.MODEL or model_root is not None:
            raise ValueError('Only the reviewed model is supported')
        return model_file

    def load(path, specification):
        if path != model_file or specification.get('sha256') != model_hash:
            raise ValueError('Procedural model changed')
        groups, lower, upper, counts = geometry.build(2)
        if set(groups) != {'coating', 'termination'} or not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.001):
            raise ValueError('Model roles or bounds changed')
        return groups, lower, upper, counts

    import mitsuba as mi
    original_load = mi.load_dict
    seen = []

    def load_with_ivory(scene, *args, **kwargs):
        body = scene.get('coating', {}).get('bsdf', {}).get('body', {})
        if body.get('diffuse_reflectance') != {'type': 'rgb', 'value': [.016, .019, .024]}:
            raise ValueError('Unexpected housing material')
        body['diffuse_reflectance'] = {'type': 'rgb', 'value': [.48, .47, .40]}
        seen.append(True)
        return original_load(scene, *args, **kwargs)

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    mi.load_dict = load_with_ivory
    try:
        renderer.generate(queue.PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    finally:
        mi.load_dict = original_load
    if (len(seen) != 1 or renderer.digest(model_file) != model_hash
        or renderer.digest(queue.__file__) != queue_hash or renderer.digest(__file__) != adapter_hash):
        raise RuntimeError('Model, queue or adapter changed during rendering')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['generator_sha256'] = model_hash
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['queue_sha256'] = queue_hash
    manifest['model']['material_note'] = 'Ivory housing and tin-coloured contacts are illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash + queue_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
