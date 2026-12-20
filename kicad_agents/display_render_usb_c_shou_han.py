"""Render the drawing-based SHOU HAN USB-C comparison with pinned studio settings."""
import argparse
import hashlib
import json
import tempfile
from pathlib import Path

import numpy as np
from kicad_agents import display_model_usb_c_shou_han as geometry
from kicad_agents import display_render as renderer
from kicad_agents import display_render_usb_c_shou_han_queue as queue
from kicad_agents.display_render_studio import studio_for_recipe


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
    recipe = queue.prepare(recipes)
    if recipes.get(queue.PART) != recipe:
        raise ValueError('Recipe differs from reviewed candidate')
    model = renderer.ROOT / queue.MODEL
    model_hash, adapter_hash = renderer.digest(model), renderer.digest(__file__)
    queue_hash = renderer.digest(queue.__file__)
    standard_studio = renderer.STUDIO
    studio = studio_for_recipe(json.loads(standard_studio.read_bytes()), recipe)
    if studio is None:
        raise ValueError('Invalid studio camera')

    def locate(relative_path, model_root=None):
        if relative_path != queue.MODEL or model_root is not None:
            raise ValueError('Only the reviewed procedural model is supported')
        return model

    def load(path, specification):
        if path != model or specification.get('sha256') != model_hash:
            raise ValueError('Procedural model changed')
        groups, lower, upper, counts = geometry.build()
        if not np.allclose(upper - lower, specification['expected_bounds_mm'], atol=.03, rtol=0):
            raise ValueError('Model bounds changed')
        return groups, lower, upper, counts

    import mitsuba as mi
    original_load = mi.load_dict
    seen = []
    gold = {'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.80, .56, .25]},
            'metallic': 1., 'roughness': .25}

    def with_gold_contacts(scene, *a, **kw):
        material = scene.get('ceramic', {}).get('bsdf', {})
        if material.get('type') != 'roughplastic':
            raise ValueError('Unexpected contact material')
        scene['ceramic']['bsdf'] = gold
        seen.append(True)
        return original_load(scene, *a, **kw)

    renderer.locate_model = locate
    renderer.load_coloured_step = load
    mi.load_dict = with_gold_contacts
    try:
        with tempfile.TemporaryDirectory(prefix='oomp_shou_han_studio_') as temp:
            renderer.STUDIO = Path(temp) / 'studio.json'
            renderer.STUDIO.write_text(json.dumps(studio), encoding='utf8')
            renderer.generate(queue.PART, output=args.output, pixels=args.pixels,
                              samples=args.samples, force=True)
    finally:
        renderer.STUDIO = standard_studio
        mi.load_dict = original_load
    if (len(seen) != 1 or renderer.digest(model) != model_hash
            or renderer.digest(__file__) != adapter_hash or renderer.digest(queue.__file__) != queue_hash
            or renderer.digest(renderer.ROOT / 'parts_source' / queue.PART / 'datasheet.pdf') != queue.DRAWING_SHA):
        raise RuntimeError('Render inputs changed during execution')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['render']['materials']['ceramic'] = gold
    manifest['model'].update(generator_sha256=model_hash, adapter_sha256=adapter_hash,
                             queue_sha256=queue_hash, drawing_sha256=queue.DRAWING_SHA,
                             material_note='Gold contact and dark plastic appearances are illustrative.')
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + model_hash + adapter_hash + queue_hash + queue.DRAWING_SHA).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
