"""Render the reviewed JST PH header with natural-ivory housing."""
import argparse
import hashlib
import json
from pathlib import Path

from kicad_agents import display_render as renderer
from kicad_agents import display_render_jst_sh_qwiic_side_4p_queue as batch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    out = Path(args.output)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError('Existing output preserved')
    recipes = json.loads(renderer.RECIPES.read_text(encoding='utf8'))
    if recipes.get(batch.PART) != batch.prepare(recipes):
        raise ValueError('Recipe differs from reviewed header candidate')
    adapter_hash = renderer.digest(__file__)
    queue_hash = renderer.digest(batch.__file__)

    import mitsuba as mi
    original_load = mi.load_dict
    seen = []

    def load_with_gold(scene, *a, **kw):
        if not isinstance(scene, dict) or scene.get('type') != 'scene':
            raise ValueError('Unexpected Mitsuba input')
        material = scene.get('coating', {}).get('bsdf', {})
        body = material.get('body', {})
        if (material.get('type') != 'blendbsdf' or body.get('type') != 'roughplastic'
            or body.get('diffuse_reflectance') != {'type': 'rgb', 'value': [.016, .019, .024]}):
            raise ValueError('Unexpected housing material; review white adapter')
        body['diffuse_reflectance'] = {'type': 'rgb', 'value': [.025, .028, .035]}
        scene['sensor']['to_world'] = scene['sensor']['to_world'] @ mi.ScalarTransform4f().scale([.8, .8, 1.])
        seen.append(True)
        return original_load(scene, *a, **kw)

    # Tilt the mating opening toward the camera; this rotates only transient mesh data.
    original_scene = renderer.render_scene
    def render_opening_up(groups, lower, upper, recipe, studio, scratch, pixels, samples):
        import numpy as np
        angle = np.deg2rad(-25.)
        c, sn = np.cos(angle), np.sin(angle)
        matrix = np.array([[1., 0., 0.], [0., c, -sn], [0., sn, c]])
        low, high = np.asarray(lower), np.asarray(upper)
        for group in groups.values():
            group['vertices'] = (np.asarray(group['vertices']) @ matrix.T).tolist()
            group['normals'] = (np.asarray(group['normals']) @ matrix.T).tolist()
        corners = np.array([[x, y, z] for x in (low[0], high[0]) for y in (low[1], high[1]) for z in (low[2], high[2])]) @ matrix.T
        return original_scene(groups, corners.min(axis=0), corners.max(axis=0), recipe, studio, scratch, pixels, samples)
    renderer.render_scene = render_opening_up
    mi.load_dict = load_with_gold
    try:
        renderer.generate(batch.PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    finally:
        mi.load_dict = original_load
        renderer.render_scene = original_scene
    if len(seen) != 1 or renderer.digest(__file__) != adapter_hash or renderer.digest(batch.__file__) != queue_hash:
        raise RuntimeError('Housing adapter or queue changed during rendering')
    path = out / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['queue_sha256'] = queue_hash
    manifest['model']['camera_note'] = 'Orthographic camera scale 0.8 for tighter framing; adapter records this override.'
    manifest['model']['display_pose'] = 'Rigid -25 degree rotation around the X axis; transient display mesh only.'
    manifest['model']['material_note'] = 'Custom black housing and tin-coloured contacts are illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash + queue_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
