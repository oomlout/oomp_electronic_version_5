"""Render the checked long-header reference model with two studio materials."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from kicad_agents import display_model_long_header as geometry
from kicad_agents import display_render as renderer
from kicad_agents import display_render_long_header_3p_queue as queue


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
        raise ValueError('Recipe differs from the reviewed candidate')
    model_file = renderer.ROOT / queue.MODEL
    model_hash = renderer.digest(model_file)
    queue_hash = renderer.digest(queue.__file__)
    adapter_hash = renderer.digest(__file__)

    def locate(relative_path, model_root=None):
        if relative_path != queue.MODEL or model_root is not None:
            raise ValueError('Only the reviewed local model adapter is supported')
        return model_file

    def load(path, specification):
        if path != model_file or specification.get('sha256') != model_hash:
            raise ValueError('Display adapter changed')
        source = renderer.ROOT / queue.STEP
        if renderer.digest(source) != queue.STEP_SHA:
            raise ValueError('Existing STEP geometry changed')
        groups, lower, upper, counts = geometry.build(source, 3, [1, 2, 3])
        if not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.02):
            raise ValueError('Display bounds changed')
        return groups, lower, upper, counts

    import mitsuba as mi
    original_load = mi.load_dict
    seen = []

    def with_gold(scene, *a, **kw):
        material = scene.get('termination', {}).get('bsdf', {})
        if (material.get('type') != 'principled' or material.get('metallic') != 1.0
            or material.get('base_color') != {'type': 'rgb', 'value': [.61, .65, .70]}):
            raise ValueError('Unexpected studio contact material')
        material['base_color'] = {'type': 'rgb', 'value': [.80, .57, .22]}
        seen.append(True)
        return original_load(scene, *a, **kw)

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    mi.load_dict = with_gold
    try:
        renderer.generate(queue.PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    finally:
        mi.load_dict = original_load
    if (len(seen) != 1 or renderer.digest(model_file) != model_hash
        or renderer.digest(queue.__file__) != queue_hash or renderer.digest(__file__) != adapter_hash
        or renderer.digest(renderer.ROOT / queue.STEP) != queue.STEP_SHA):
        raise RuntimeError('Model, queue or adapter changed during rendering')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf-8'))
    manifest['model'].update(source_step=queue.STEP, source_step_sha256=queue.STEP_SHA,
                             generator_sha256=model_hash, adapter_sha256=adapter_hash,
                             queue_sha256=queue_hash,
                             material_note='Gold-coloured contacts are an illustrative family finish.')
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash + queue_hash + queue.STEP_SHA).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
