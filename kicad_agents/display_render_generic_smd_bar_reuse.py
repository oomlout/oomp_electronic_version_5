"""Reuse a reviewed generic SMD LED studio and mat image for an equivalent variant."""
import argparse
import copy
import hashlib
import json
import shutil
from pathlib import Path

from kicad_agents import display_render as renderer
from kicad_agents import display_render_generic_smd_bar as family
from kicad_agents import mat_render_action as mat
from working_oomp_populate_display_render import unmarked_visual_recipe, reused_image_valid


def json_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def prepare(part, pilot, output):
    if part == pilot:
        raise ValueError('The pilot must be a different part')
    recipes = json.loads(renderer.RECIPES.read_bytes())
    candidate = family.recipe(part)
    if recipes.get(part) != candidate or recipes.get(pilot) != family.recipe(pilot):
        raise ValueError('A candidate or pilot recipe changed')
    if unmarked_visual_recipe(candidate) != unmarked_visual_recipe(recipes[pilot]):
        raise ValueError('Packages or lens treatments differ')
    out = Path(output)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError('Existing output preserved')
    source = renderer.ROOT / 'parts' / pilot / 'data/display_render'
    source_manifest = source / 'manifest.json'
    original = json.loads(source_manifest.read_bytes())
    studio = json.loads(renderer.STUDIO.read_bytes())
    adapters = (renderer.digest(family.GEOMETRY), renderer.digest(family.__file__))
    if (not mat.current(source) or original.get('part_id') != pilot
            or original.get('reused_image') or original.get('recipe') != recipes[pilot]
            or original.get('studio') != studio or original.get('purpose') != 'display_only'
            or original.get('renderer_source_sha256') != renderer.digest(renderer.__file__)
            or original['model'].get('adapter_sha256') != adapters[0]
            or original['model'].get('material_adapter_sha256') != adapters[1]
            or original['marking'].get('text') != ''
            or original['render'].get('pixels') != 1400 or original['render'].get('samples') != 256
            or original['render'].get('nonfinite_pixels_repaired') != 0
            or set(original.get('artifacts', {})) != {'render.png', 'preview.webp'}):
        raise ValueError('Pilot is not the current reviewed render and mat')
    for name, entry in original['artifacts'].items():
        path = source / name
        if not path.is_file() or path.stat().st_size != entry['bytes'] or renderer.digest(path) != entry['sha256']:
            raise ValueError(f'Pilot artifact changed: {name}')
    if renderer.digest(renderer.locate_model(candidate['model']['relative_path'])) != candidate['model']['sha256']:
        raise ValueError('KiCad model changed')

    def fingerprint(recipe):
        inputs = {'recipe': recipe, 'studio': studio, 'pixels': 1400, 'samples': 256,
                  'variant': original['render']['variant'], 'renderer_sha256': original['renderer_source_sha256'],
                  'marking_code_sha256': renderer.digest(Path(renderer.__file__).with_name('package_markings.py')),
                  'font_sha256': None, 'runtime': original['runtime']}
        return hashlib.sha256((json_hash(inputs) + ''.join(adapters)).encode('ascii')).hexdigest()

    if original['input_fingerprint'] != fingerprint(recipes[pilot]):
        raise ValueError('Pilot fingerprint no longer matches the reviewed inputs')
    evidence = candidate['marking']['evidence']
    if renderer.digest(renderer.ROOT / evidence['file']) != evidence['sha256']:
        raise ValueError('Family evidence changed')
    manifest = copy.deepcopy(original)
    manifest['part_id'] = part
    manifest['recipe'] = candidate
    manifest['recipe_sha256'] = json_hash(candidate)
    manifest['input_fingerprint'] = fingerprint(candidate)
    manifest['marking']['evidence_sha256'] = evidence['sha256']
    manifest['reused_image'] = {'source_part': pilot, 'source_manifest_sha256': renderer.digest(source_manifest)}
    manifest['render']['reused_image'] = {'pilot_part_id': pilot,
        'pilot_manifest_sha256': renderer.digest(source_manifest),
        'reason': 'Identical reviewed unpowered package geometry, lens, studio and cathode bar.'}
    manifest['render']['reuse_adapter_sha256'] = renderer.digest(__file__)
    if not reused_image_valid(manifest, candidate, studio):
        raise ValueError('Catalogue reuse validation failed')
    out.mkdir(parents=True, exist_ok=True)
    for name in (*original['artifacts'], *mat.OUTPUTS):
        with (source / name).open('rb') as src, (out / name).open('xb') as dst:
            shutil.copyfileobj(src, dst)
    (out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')
    mat_source = source / 'mat_manifest.json'
    mat_manifest = copy.deepcopy(json.loads(mat_source.read_bytes()))
    mat_manifest['part_id'] = part
    mat_manifest['inputs'] = mat.inputs(out)
    mat_manifest['reused_image'] = {'source_part': pilot, 'source_mat_manifest_sha256': renderer.digest(mat_source),
                                    'reason': 'Identical reviewed package geometry, materials and mat view.'}
    (out / 'mat_manifest.json').write_text(json.dumps(mat_manifest, indent=2) + '\n', encoding='utf8')
    if not mat.current(out):
        raise ValueError('Reused mat failed validation')
    print(f'Prepared verified shared studio and mat images for {part} from {pilot}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part')
    parser.add_argument('--pilot', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    prepare(args.part, args.pilot, args.output)
