"""Render the checked XHP-2(10.0)-U reference housing in natural-white material."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from kicad_agents import display_model_xh_housing as geometry
from kicad_agents import display_render as renderer
from kicad_agents import display_render_jst_xhp_2_10u_queue as queue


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
    adapter_hash = renderer.digest(__file__)
    queue_hash = renderer.digest(queue.__file__)

    def locate(relative_path, model_root=None):
        if relative_path != queue.MODEL or model_root is not None:
            raise ValueError('Only the reviewed model adapter is supported')
        return model_file

    def load(path, specification):
        if path != model_file or specification.get('sha256') != model_hash:
            raise ValueError('Display adapter changed')
        source = renderer.ROOT / queue.STEP
        if renderer.digest(source) != queue.STEP_SHA:
            raise ValueError('Source STEP changed')
        groups, lower, upper, counts = geometry.build(source, specification['expected_bounds_mm'])
        if not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.02):
            raise ValueError('Display bounds changed')
        return groups, lower, upper, counts

    import mitsuba as mi
    original_load = mi.load_dict
    seen = []

    def with_natural_white(scene, *a, **kw):
        body = scene.get('coating', {}).get('bsdf', {}).get('body', {})
        if body.get('diffuse_reflectance') != {'type': 'rgb', 'value': [.016, .019, .024]}:
            raise ValueError('Unexpected housing material')
        body['diffuse_reflectance'] = {'type': 'rgb', 'value': [.48, .47, .43]}
        seen.append(True)
        return original_load(scene, *a, **kw)

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    mi.load_dict = with_natural_white
    try:
        renderer.generate(queue.PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    finally:
        mi.load_dict = original_load
    if (len(seen) != 1 or renderer.digest(model_file) != model_hash
        or renderer.digest(__file__) != adapter_hash or renderer.digest(queue.__file__) != queue_hash
        or renderer.digest(renderer.ROOT / queue.STEP) != queue.STEP_SHA):
        raise RuntimeError('Model or adapter changed during rendering')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model'].update(source_step=queue.STEP, source_step_sha256=queue.STEP_SHA,
                             generator_sha256=model_hash, adapter_sha256=adapter_hash,
                             queue_sha256=queue_hash,
                             material_note='Natural-white PA 6 is an illustrative material appearance.')
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash + queue_hash + queue.STEP_SHA).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
