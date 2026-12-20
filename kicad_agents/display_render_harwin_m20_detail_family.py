"""Render a staged Harwin M20-106 housing with reviewed side details."""
import argparse
import hashlib
from importlib import import_module
import json
from pathlib import Path

import numpy as np
from kicad_agents import display_model_harwin_housing_detail as geometry
from kicad_agents import display_render as renderer
from kicad_agents import display_render_harwin_m20_detail_batch as batch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positions', type=int, choices=range(1, 6))
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    n = args.positions
    queue = import_module(f'kicad_agents.display_render_harwin_m20_detail_{n}p_queue')
    original = batch.original_queue(n)
    out = Path(args.output)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError('Existing output preserved')
    recipes = json.loads(renderer.RECIPES.read_bytes())
    if recipes.get(queue.PART) != queue.prepare(recipes):
        raise ValueError('Recipe differs from reviewed candidate')
    model = renderer.ROOT / batch.MODEL
    source = renderer.ROOT / original.STEP
    model_hash, source_hash = renderer.digest(model), renderer.digest(source)
    adapter_hash, queue_hash, batch_hash = renderer.digest(__file__), renderer.digest(queue.__file__), renderer.digest(batch.__file__)
    if source_hash != original.STEP_SHA:
        raise ValueError('Reference STEP changed')

    def locate(relative_path, model_root=None):
        if relative_path != batch.MODEL or model_root is not None:
            raise ValueError('Only the reviewed model adapter is supported')
        return model

    def load(path, specification):
        if path != model or specification.get('sha256') != model_hash:
            raise ValueError('Display model changed')
        groups, lower, upper, counts = geometry.build(source, specification['expected_bounds_mm'], n)
        if not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.03, rtol=0):
            raise ValueError('Display bounds changed')
        return groups, lower, upper, counts

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    renderer.generate(queue.PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if (renderer.digest(model) != model_hash or renderer.digest(source) != source_hash
            or renderer.digest(__file__) != adapter_hash or renderer.digest(queue.__file__) != queue_hash
            or renderer.digest(batch.__file__) != batch_hash
            or renderer.digest(renderer.ROOT / 'parts_source' / queue.PART / 'datasheet.pdf') != original.DRAWING_SHA):
        raise RuntimeError('A render input changed during execution')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model'].update(source_step=original.STEP, source_step_sha256=source_hash,
        generator_sha256=model_hash, adapter_sha256=adapter_hash, queue_sha256=queue_hash,
        batch_source_sha256=batch_hash, drawing_sha256=original.DRAWING_SHA,
        material_note='Black PPE+PS appearance and unpainted detail proportions are illustrative.')
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + source_hash + adapter_hash + queue_hash + batch_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
