"""Render a staged member of the twenty-one-to-twenty-five-position equal-pin header batch."""
import argparse
import hashlib
from importlib import import_module
import json
from pathlib import Path

import numpy as np
from kicad_agents import display_model_long_header as geometry
from kicad_agents import display_render as renderer
from kicad_agents import display_render_long_header_batch_21_25 as batch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positions', type=int, choices=sorted(batch.STEP_HASHES))
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    n = args.positions
    queue = import_module(f'kicad_agents.display_render_long_header_{n}p_queue')
    out = Path(args.output)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError('Existing output preserved')
    recipes = json.loads(renderer.RECIPES.read_bytes())
    if recipes.get(queue.PART) != queue.prepare(recipes):
        raise ValueError('Recipe differs from reviewed candidate')
    model_file = renderer.ROOT / batch.MODEL
    source = renderer.ROOT / 'parts_source' / queue.PART / 'model_3d.step'
    model_hash, source_hash = renderer.digest(model_file), renderer.digest(source)
    queue_hash, adapter_hash = renderer.digest(queue.__file__), renderer.digest(__file__)
    batch_hash = renderer.digest(batch.__file__)
    if source_hash != batch.STEP_HASHES[n]:
        raise ValueError('Source STEP changed')

    def locate(relative_path, model_root=None):
        if relative_path != batch.MODEL or model_root is not None:
            raise ValueError('Only the reviewed model adapter is supported')
        return model_file

    def load(path, specification):
        if path != model_file or specification.get('sha256') != model_hash:
            raise ValueError('Display adapter changed')
        groups, lower, upper, counts = geometry.build(source, n, list(range(1, n + 1)))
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
            raise ValueError('Unexpected contact material')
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
        or renderer.digest(source) != source_hash or renderer.digest(batch.__file__) != batch_hash):
        raise RuntimeError('A render source changed during execution')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf-8'))
    manifest['model'].update(source_step=source.relative_to(renderer.ROOT).as_posix(),
                             source_step_sha256=source_hash, generator_sha256=model_hash,
                             adapter_sha256=adapter_hash, queue_sha256=queue_hash,
                             batch_source_sha256=batch_hash,
                             material_note='Gold-coloured contacts are an illustrative family finish.')
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash + queue_hash + source_hash + batch_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
