"""Render an explicitly selected KiCad package with evidence-backed display markings.

No CAD/mesh exports are retained. STEP tessellation and textures are temporary.
Run: python -m kicad_agents.display_render electronic_resistor_0603_10000_ohm
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from importlib.metadata import version

from helper.three_d.kicad_step.step import locate_model, load_coloured_step, scale_display_geometry
from helper.render.studio.markings import marking_text
from helper.render.studio.textures import digest, find_font, create_axial_band_texture
from helper.render.studio.scene import repair_nonfinite_pixels
from helper.render.studio.textures import create_textures
from helper.render.studio.scene import write_meshes, render_variant, render_scene as _scene


def render_scene(groups, lower, upper, recipe, studio, scratch, pixels, samples):
    # Existing fuse adapters inject their own end-face mesh writer.
    return _scene(groups, lower, upper, recipe, studio, scratch, pixels, samples,
                  mesh_writer=write_meshes)


ROOT = Path(__file__).resolve().parents[1]
RECIPES = ROOT / 'source_file/display_render/recipes.json'
STUDIO = ROOT / 'source_file/display_render/studio.json'

# Existing queues hash this module. Include every extracted implementation in
# that identity and reject edits until the new version has been reviewed.
RENDER_SOURCES = {
    "helper/render/studio/textures.py": "a1b2e47e6699acecf5c4ece57f8f2fbbb24136c30a47c951ed53e9335c5546c3",
    "helper/render/studio/markings.py": "7f8c98dc688c7e93fc1d74dd3122f98442c1a439bd6a891f42054eb06b7c03d5",
    "helper/render/studio/scene.py": "3bc9ca3e980fcf7129bb920b34569326ac9cfa6c8a789cce6038988e3145b0be",
    "helper/three_d/kicad_step/step.py": "7a59f0f0298664a765178d02bc93ded1753feac857d5b43b9f94101a7bf59ea3",
    "helper/three_d/kicad_step/orientation.py": "029632ebe87bfb1483de3dccc1bd2a39af3ffd4b8f9f44dd5000a4ae7312ba68"
}


def check_sources():
    for name, expected in RENDER_SOURCES.items():
        if digest(Path(__file__).resolve().parents[1] / name) != expected:
            raise ValueError(f"Review changed renderer source before use: {name}")


check_sources()


def generate(part_id, *, model_root=None, output=None, pixels=None, samples=None, check=False, force=False):
    from PIL import Image
    recipes = json.loads(RECIPES.read_text(encoding='utf-8'))
    if part_id not in recipes:
        raise ValueError('No reviewed display recipe for this exact component. Add evidence before rendering.')
    recipe = recipes[part_id]
    if recipe.get('family') == 'radial_aluminum_capacitor':
        raise ValueError('Use kicad_agents.display_render_radial for radial aluminum capacitors')
    studio = json.loads(STUDIO.read_text(encoding='utf-8'))
    model_path = locate_model(recipe['model']['relative_path'], model_root)
    if digest(model_path) != recipe['model']['sha256']:
        raise ValueError('KiCad model changed. Review geometry/colours and update its pinned hash explicitly.')
    text = marking_text(recipe['marking'])
    evidence = ROOT / recipe['marking']['evidence']['file']
    if not evidence.is_file():
        raise FileNotFoundError(f'Marking evidence missing: {evidence}')
    if digest(evidence) != recipe['marking']['evidence']['sha256']:
        raise ValueError('Marking evidence changed. Recheck the page and policy before updating its hash.')
    destination = Path(output) if output else ROOT / 'parts' / part_id / 'data/display_render'
    pixels = pixels or recipe['output']['pixels']
    samples = samples or recipe['output']['samples']
    if not 128 <= pixels <= 4096 or not 1 <= samples <= 4096:
        raise ValueError('Pixels must be 128–4096 and samples 1–4096')
    runtime = {name: version(name) for name in ('cadquery', 'cadquery-ocp', 'mitsuba', 'drjit', 'numpy', 'Pillow', 'opencv-python-headless')}
    axial = recipe.get('family') == 'axial_resistor'
    inputs = {'recipe': recipe, 'studio': studio, 'pixels': pixels, 'samples': samples,
              'variant': render_variant(),
              'renderer_sha256': digest(__file__), 'marking_code_sha256': RENDER_SOURCES['helper/render/studio/markings.py'],
              'font_sha256': digest(find_font(recipe['marking']['font_file'])) if text and not axial else None,
              'runtime': runtime}
    orientation = recipe['model'].get('display_orientation')
    if orientation is not None:
        if orientation != 'to220_face_up':
            raise ValueError(f'Unreviewed display orientation {orientation!r}')
        inputs['orientation_adapter_sha256'] = RENDER_SOURCES['helper/three_d/kicad_step/orientation.py']
    fingerprint = hashlib.sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()
    manifest_file = destination / 'manifest.json'
    if not check and not force and manifest_file.is_file():
        existing = json.loads(manifest_file.read_text(encoding='utf-8'))
        if (existing.get('input_fingerprint') == fingerprint
            and all((destination / name).is_file() and digest(destination/name) == item['sha256']
                    for name, item in existing.get('artifacts', {}).items())
            and set(existing.get('artifacts', {})) == {'render.png', 'preview.webp'}):
            print(f'Reused verified render cache: {destination}', flush=True)
            return
    groups, lower, upper, colour_counts = load_coloured_step(model_path, recipe['model'])
    source_bounds = (upper - lower).tolist()
    if orientation == 'to220_face_up':
        from helper.three_d.kicad_step.orientation import orient_to220_face_up
        lower, upper = orient_to220_face_up(groups, lower, upper)
    if 'display_scale_xyz' in recipe['model']:
        lower, upper = scale_display_geometry(groups, lower, upper, recipe['model']['display_scale_xyz'])
    print(f'{part_id}: {text!r}; bounds {(upper-lower).tolist()} mm; {sum(len(g["triangles"]) for g in groups.values())} triangles', flush=True)
    if check:
        return
    destination.mkdir(parents=True, exist_ok=True)
    # Temporary directory owns all intermediate geometry. No STL, STEP, GLB or
    # Blender scene is written into the catalogue by this pipeline.
    with tempfile.TemporaryDirectory(prefix='oomp-display-') as temporary:
        scratch = Path(temporary)
        font = create_textures(recipe['marking'], '' if axial else text, upper - lower, scratch)
        if axial:
            create_axial_band_texture(recipe['marking'], lower, upper, scratch)
        pixels_rgb, settings = render_scene(groups, lower, upper, recipe, studio, scratch, pixels, samples)
        picture = Image.fromarray(pixels_rgb)
        picture.save(destination / 'render.png', optimize=True)
        picture.thumbnail((recipe['output']['thumbnail_pixels'], recipe['output']['thumbnail_pixels']), Image.Resampling.LANCZOS)
        picture.save(destination / 'preview.webp', quality=90, method=6)
    manifest = {
        'schema_version': 1, 'part_id': part_id, 'purpose': 'display_only', 'recipe': recipe,
        'input_fingerprint': fingerprint, 'runtime': runtime,
        'recipe_sha256': hashlib.sha256(json.dumps(recipe, sort_keys=True).encode()).hexdigest(),
        'model': {'relative_path': recipe['model']['relative_path'], 'sha256': digest(model_path),
                  'actual_bounds_mm': (upper-lower).tolist(), 'source_face_colours': colour_counts,
                  'triangle_count': sum(len(g['triangles']) for g in groups.values()),
                  'source_header': model_path.read_text(encoding='utf-8').split('FILE_DESCRIPTION')[0]},
        'marking': {'text': text, 'font': font, 'evidence_sha256': digest(evidence)},
        'studio': studio, 'render': settings,
        'renderer_source_sha256': digest(__file__),
        'artifacts': {name: {'sha256': digest(destination/name), 'bytes': (destination/name).stat().st_size}
                      for name in ['render.png', 'preview.webp']},
    }
    if 'display_scale_xyz' in recipe['model']:
        manifest['model']['source_bounds_mm'] = source_bounds
        manifest['model']['display_scale_xyz'] = recipe['model']['display_scale_xyz']
    if orientation is not None:
        manifest['model']['source_bounds_mm'] = source_bounds
        manifest['model']['display_orientation'] = orientation
        manifest['model']['orientation_adapter_sha256'] = inputs['orientation_adapter_sha256']
    (destination / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    print(f'Rendered {destination} ({settings["seconds"]} seconds)', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part_id')
    parser.add_argument('--model-root')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--force', action='store_true', help='Re-render even when all cached input/artifact hashes match')
    args = parser.parse_args()
    generate(**vars(args))


if __name__ == '__main__':
    main()
