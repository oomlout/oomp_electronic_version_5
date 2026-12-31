"""Verify a full studio render, then optionally install it and refresh its exact catalogue page."""
import argparse
import hashlib
from importlib import import_module
import json
import math
from pathlib import Path
import re
import shutil
import tempfile

from PIL import Image
import yaml

from kicad_agents.display_render import ROOT, RECIPES, STUDIO, digest, locate_model
from kicad_agents import display_render_package_pilots as pilots
from kicad_agents.package_markings import marking_text
from kicad_agents.display_render_studio import studio_for_recipe
from working_oomp_populate_display_render import renderer_source_available


def check(condition, message):
    if not condition:
        raise ValueError(message)


def validate(part_id, folder, queue=None):
    check(re.fullmatch(r'electronic_[a-z0-9_]+', part_id), 'Expected an exact catalogue ID')
    recipes = json.loads(RECIPES.read_bytes())
    recipe = recipes[part_id]
    m = json.loads((folder / 'manifest.json').read_bytes())
    geometry = m['model']
    if queue:
        check(re.fullmatch(r'display_render_\w+_queue', queue), 'Use the basename of a reviewed queue module')
        if ('studio_bridge_sha256' in recipe['model']
                and not (ROOT / 'kicad_agents' / (queue + '.py')).is_file()):
            from kicad_agents.intake_render import _REVIEWED_LED_RENDERERS
            name = queue.removesuffix('_queue')
            check(_REVIEWED_LED_RENDERERS.get(part_id) == name, 'Unregistered drawing adapter')
            module = import_module('kicad_agents.' + name)
            check(module.PART == part_id, 'Drawing selects another part')
            expected = module.recipe()
        else:
            module = import_module('kicad_agents.' + queue)
            check(module.PART == part_id, 'Queue selects another part')
            expected = module.prepare(recipes)
        adapter = Path(module.__file__).with_name(queue.removesuffix('_queue') + '.py')
        # These reviewed header queues share one renderer per batch. Select
        # only the exact known queue/implementation pair, retaining the same
        # hash check used for single-part adapters.
        if not adapter.is_file():
            family = getattr(getattr(module, 'prepare_for', None), '__module__', '')
            if (re.fullmatch(r'display_render_long_header_(?:1|2|4|5)p_queue', queue)
                and family == 'kicad_agents.display_render_long_header_batch'):
                adapter = Path(module.__file__).with_name('display_render_long_header_family.py')
            elif (re.fullmatch(r'display_render_long_header_(?:6|7|8|9|10)p_queue', queue)
                  and family == 'kicad_agents.display_render_long_header_batch_06_10'):
                adapter = Path(module.__file__).with_name('display_render_long_header_family_06_10.py')
            elif (re.fullmatch(r'display_render_long_header_(?:11|12|13|14|15)p_queue', queue)
                  and family == 'kicad_agents.display_render_long_header_batch_11_15'):
                adapter = Path(module.__file__).with_name('display_render_long_header_family_11_15.py')
            elif (re.fullmatch(r'display_render_long_header_(?:16|17|18|19|20)p_queue', queue)
                  and family == 'kicad_agents.display_render_long_header_batch_16_20'):
                adapter = Path(module.__file__).with_name('display_render_long_header_family_16_20.py')
            elif (re.fullmatch(r'display_render_long_header_(?:21|22|23|24|25)p_queue', queue)
                  and family == 'kicad_agents.display_render_long_header_batch_21_25'):
                adapter = Path(module.__file__).with_name('display_render_long_header_family_21_25.py')
            elif (re.fullmatch(r'display_render_long_header_(?:26|27|28|29|30)p_queue', queue)
                  and family == 'kicad_agents.display_render_long_header_batch_26_30'):
                adapter = Path(module.__file__).with_name('display_render_long_header_family_26_30.py')
            elif (re.fullmatch(r'display_render_long_header_(?:31|32|33|34|35)p_queue', queue)
                  and family == 'kicad_agents.display_render_long_header_batch_31_35'):
                adapter = Path(module.__file__).with_name('display_render_long_header_family_31_35.py')
            elif (re.fullmatch(r'display_render_long_header_(?:36|37|38|39|40)p_queue', queue)
                  and family == 'kicad_agents.display_render_long_header_batch_36_40'):
                adapter = Path(module.__file__).with_name('display_render_long_header_family_36_40.py')
            elif (re.fullmatch(r'display_render_oobb_(?:basic|i2c|motor|stepper|power)_queue', queue)
                  and family == 'kicad_agents.display_render_oobb_basic_batch'):
                adapter = Path(module.__file__).with_name('display_render_oobb_basic_family.py')
            elif (re.fullmatch(r'display_render_oobb_vertical_(?:2|3|4|5|6)_queue', queue)
                  and family == 'kicad_agents.display_render_oobb_vertical_2_6_batch'):
                adapter = Path(module.__file__).with_name('display_render_oobb_vertical_2_6_family.py')
            elif (re.fullmatch(r'display_render_oobb_vertical_(?:7|8|9|10)_queue', queue)
                  and family == 'kicad_agents.display_render_oobb_vertical_7_10_batch'):
                adapter = Path(module.__file__).with_name('display_render_oobb_vertical_7_10_family.py')
            elif (re.fullmatch(r'display_render_harwin_m20_detail_[1-5]p_queue', queue)
                  and family == 'kicad_agents.display_render_harwin_m20_detail_batch'):
                adapter = Path(module.__file__).with_name('display_render_harwin_m20_detail_family.py')
                batch_source = Path(module.__file__).with_name('display_render_harwin_m20_detail_batch.py')
                check(geometry.get('batch_source_sha256') == digest(batch_source), 'Changed Harwin detail batch source')
            elif (re.fullmatch(r'display_render_jst_ph_sm4_(?:[3-9]|1[0-6])p_queue', queue)
                  and family == 'kicad_agents.display_render_jst_ph_sm4_family'):
                adapter = Path(module.__file__).with_name('display_render_jst_ph_sm4_family.py')
                legacy = 'a8c11522de6494d0de0b2bca5585cabfa78fa8d33e7b75e03035d9ceec9e51e1'
                if re.fullmatch(r'display_render_jst_ph_sm4_[3-6]p_queue', queue) and geometry.get('adapter_sha256') == legacy:
                    adapter = ROOT / 'source_file/display_render/renderer_versions' / (legacy + '.py')
            elif (re.fullmatch(r'display_render_jst_ph_sm4_side_(?:[2-9]|1[0-4])p_queue', queue)
                  and family == 'kicad_agents.display_render_jst_ph_sm4_side_family'):
                adapter = Path(module.__file__).with_name('display_render_jst_ph_sm4_side_family.py')
            elif (re.fullmatch(r'display_render_4ucon_1406_[4-8]p_queue', queue)
                  and family == 'kicad_agents.display_render_4ucon_1406_family'):
                adapter = Path(module.__file__).with_name('display_render_4ucon_1406_family.py')
            elif (re.fullmatch(r'display_render_idc_box_header_(?:c340[56]|c566[15])_queue', queue)
                  and family == 'kicad_agents.display_render_idc_box_header_family'):
                adapter = Path(module.__file__).with_name('display_render_idc_box_header_family.py')
        # This reviewed SK6805 bundle predates correction of the nominal vs.
        # maximum-height source check; retain its exact reviewed adapter bytes.
        legacy_sk = '9bb5bb1a9ec345fa2b76e4ef4f45945fb6d68206af31d69832e134faf42c6de8'
        if queue == 'display_render_sk6805_ec15_queue' and geometry.get('adapter_sha256') == legacy_sk:
            adapter = ROOT / 'source_file/display_render/renderer_versions' / (legacy_sk + '.py')
        if adapter.is_file() or 'adapter_sha256' in geometry:
            check(adapter.is_file() and geometry.get('adapter_sha256') == digest(adapter), 'Missing or changed model adapter')
        if 'queue_sha256' in geometry:
            check(geometry['queue_sha256'] == digest(module.__file__), 'Queue hash differs')
    else:
        expected = pilots.prepare(part_id)
    check(m['part_id'] == part_id and m['recipe'] == recipe == expected, 'Source identity or selected recipe differs')
    check(m['recipe_sha256'] == hashlib.sha256(json.dumps(recipe, sort_keys=True).encode()).hexdigest(), 'Recipe digest differs')
    expected_studio = studio_for_recipe(json.loads(STUDIO.read_bytes()), recipe)
    check(expected_studio is not None and m['studio'] == expected_studio and renderer_source_available(m['renderer_source_sha256']),
          'Unknown renderer source or studio setup')
    check(not m.get('reused_image') and not m.get('composite'), 'Use the separate reuse/composite validation workflow')
    model = recipe['model']
    name = model['relative_path']
    path = ROOT / name if name.startswith('kicad_agents/') else locate_model(name)
    check(geometry['relative_path'] == name and digest(path) == model['sha256'] == geometry['sha256'], 'Model identity differs')
    expected_bounds = [v*s for v, s in zip(model['expected_bounds_mm'], model.get('display_scale_xyz', [1, 1, 1]), strict=True)]
    check(len(geometry['actual_bounds_mm']) == len(expected_bounds) == 3 and all(
        math.isclose(a, b, abs_tol=model['dimension_tolerance_mm']) for a, b in zip(geometry['actual_bounds_mm'], expected_bounds)),
        'Display envelope differs')
    evidence = recipe['marking']['evidence']
    check(digest(ROOT / evidence['file']) == evidence['sha256'] == m['marking']['evidence_sha256']
          and m['marking']['text'] == marking_text(recipe['marking']), 'Marking or evidence differs')
    validate_images(folder, m, recipe)
    return m


def validate_images(folder, manifest, recipe):
    settings = manifest['render']
    output = recipe['output']
    check(settings['pixels'] == output['pixels'] and settings['samples'] == output['samples']
          and settings['nonfinite_pixels_repaired'] == 0, 'Preview settings or nonfinite pixels in final')
    if 'unlit_lens_linear_rgb' in recipe:
        lens = settings['materials']['ceramic']
        check(lens.get('type') == 'principled' and lens['base_color']['value'] == recipe['unlit_lens_linear_rgb']
              and 0 < lens.get('spec_trans', 0) < 1, 'Unlit resin material differs')
    artifacts = manifest['artifacts']
    check(set(artifacts) == {'render.png', 'preview.webp'}, 'Unexpected render files')
    for filename, item in artifacts.items():
        artifact = folder / filename
        check(digest(artifact) == item['sha256'] and artifact.stat().st_size == item['bytes'], f'Damaged {filename}')
        with Image.open(artifact) as image:
            size = output['pixels'] if filename == 'render.png' else min(output['pixels'], output['thumbnail_pixels'])
            check(image.size == (size, size), f'Unexpected image size in {filename}')
            image.verify()


def install(part_id, folder, manifest):
    # Same-volume rename exposes all three files at once. A retry after page
    # generation failed can resume only from the identical validated output.
    dest = ROOT / 'parts' / part_id / 'data/display_render'
    names = ['manifest.json', *manifest['artifacts']]
    if dest.exists():
        check(all((dest / n).is_file() and digest(dest / n) == digest(folder / n) for n in names),
              'Another render is already installed. Inspect it before replacement.')
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        reviewed_manifest = digest(folder / 'manifest.json')
        with tempfile.TemporaryDirectory(dir=dest.parent) as staging:
            bundle = Path(staging) / 'display_render'
            bundle.mkdir()
            for name in names:
                shutil.copy2(folder / name, bundle / name)
            check(digest(bundle / 'manifest.json') == reviewed_manifest
                  and json.loads((bundle / 'manifest.json').read_bytes()) == manifest
                  and all(digest(bundle / name) == details['sha256'] for name, details in manifest['artifacts'].items()),
                  'Scratch render changed during installation')
            bundle.rename(dest)
    from kicad_agents.publish_display_render import publish
    source = ROOT / 'parts_source' / part_id / 'working.yaml'
    before = yaml.safe_load(source.read_bytes())
    publish(part_id)
    after = yaml.safe_load(source.read_bytes())
    before.pop('display_render', None)
    metadata = after.pop('display_render')
    check(before == after, 'Source fields outside display metadata changed')
    part = dest.parent.parent
    check(yaml.safe_load((part / 'working.yaml').read_bytes())['display_render'] == metadata, 'Generated metadata differs')
    readme = (part / 'README.md').read_text(encoding='utf8')
    check(all(metadata[k] in readme for k in ['image', 'provenance']), 'README links missing')
    check(metadata['image'] in (part / 'web.yaml').read_text(encoding='utf8'), 'Web manifest image missing')
    print('Published and checked', part_id)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part_id')
    parser.add_argument('folder', type=Path)
    parser.add_argument('--queue', help='Existing single-part queue to recheck, e.g. display_render_mdd_her303_queue')
    parser.add_argument('--publish', action='store_true', help='Install after visually inspecting the final')
    args = parser.parse_args()
    manifest = validate(args.part_id, args.folder, args.queue)
    print('Verified', args.part_id, manifest['artifacts']['render.png']['sha256'])
    if args.publish:
        install(args.part_id, args.folder, manifest)


if __name__ == '__main__':
    main()
