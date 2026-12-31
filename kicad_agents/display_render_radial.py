"""Experimental radial capacitor display renderer with curved sleeve markings.

No CAD/mesh exports are retained. STEP tessellation and textures are temporary.
Use an explicitly staged radial recipe and inspect a low-resolution preview
before enabling publication.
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
from helper.render.radial.working import radial_palette, PALETTES
from helper.render.radial.sleeve import (
    straight_sleeve_triangles, stretch_sleeve, sleeve_triangle_uv,
    write_meshes, replace_grooved_top, prepare_radial,
)
from helper.render.radial.textures import create_textures, create_radial_textures
from helper.render.radial.scene import render_scene, render_variant


ROOT = Path(__file__).resolve().parents[1]
RECIPES = ROOT / 'source_file/display_render/recipes.json'
STUDIO = ROOT / 'source_file/display_render/studio.json'

# Existing queues hash this module. Include every extracted implementation in
# that identity and reject edits until the new version has been reviewed.
RENDER_SOURCES = {
    "helper/render/studio/textures.py": "40a396a1a572b75eb91d1e979ae3a89e7007fd5c642fbc59df039affd5c19942",
    "helper/render/studio/markings.py": "7f8c98dc688c7e93fc1d74dd3122f98442c1a439bd6a891f42054eb06b7c03d5",
    "helper/render/studio/scene.py": "3bc9ca3e980fcf7129bb920b34569326ac9cfa6c8a789cce6038988e3145b0be",
    "helper/three_d/kicad_step/step.py": "7a59f0f0298664a765178d02bc93ded1753feac857d5b43b9f94101a7bf59ea3",
    "helper/render/radial/working.py": "52c3380a7568c2033a4dc6389edf12dc1bd7b4ac2fcae1b1d05b494acc006c35",
    "helper/render/radial/textures.py": "dcbeda9c8d54ccba1915ca6178a87462a6965b0da27ead64e42f501d9891f15f",
    "helper/render/radial/scene.py": "52e8189e7a5138fda976a51147b009d964b3beb3704b5f35a0a163b434bad1b9",
    "helper/render/radial/sleeve.py": "a4cabce99f8d976af2c6f433ca22ff348d0c3b04829e2ef3298a99d0d332f2ac"
}


def check_sources():
    for name, expected in RENDER_SOURCES.items():
        if digest(Path(__file__).resolve().parents[1] / name) != expected:
            raise ValueError(f"Review changed renderer source before use: {name}")


check_sources()


def radial_studio(recipe):
    studio = json.loads(STUDIO.read_text(encoding='utf-8'))
    if 'camera_direction' in recipe:
        from kicad_agents.display_render_studio import studio_for_recipe
        studio = studio_for_recipe(studio, recipe)
        if studio is None:
            raise ValueError('Invalid radial camera direction')
    return studio


def generate(part_id, *, model_root=None, output=None, pixels=None, samples=None, check=False, force=False):
    from PIL import Image
    recipes = json.loads(RECIPES.read_text(encoding='utf-8'))
    if part_id not in recipes:
        raise ValueError('No reviewed display recipe for this exact component. Add evidence before rendering.')
    recipe = recipes[part_id]
    if recipe.get('family') != 'radial_aluminum_capacitor':
        raise ValueError('This experimental renderer only accepts reviewed radial capacitors')
    # The sleeve UVs and the camera must use the same viewing direction.
    studio = radial_studio(recipe)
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
    groups, lower, upper = prepare_radial(groups, lower, upper, recipe, studio)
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
        font = create_radial_textures(recipe['marking'], text, recipe['model']['radial_stretch'], scratch)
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
    manifest['model']['source_bounds_mm'] = source_bounds
    manifest['model']['radial_stretch'] = recipe['model']['radial_stretch']
    if 'display_scale_xyz' in recipe['model']:
        manifest['model']['source_bounds_mm'] = source_bounds
        manifest['model']['display_scale_xyz'] = recipe['model']['display_scale_xyz']
    (destination / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    print(f"Studio backend: {settings['variant']}", flush=True)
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
