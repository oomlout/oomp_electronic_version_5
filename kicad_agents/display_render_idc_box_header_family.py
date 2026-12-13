"""Render drawing-based vertical IDC box headers with the catalogue studio."""
import argparse
import hashlib
from importlib import import_module
import json
from pathlib import Path
from unittest.mock import patch

import yaml

from kicad_agents import display_model_idc_box_header as geometry
from kicad_agents import display_render as renderer


MODEL = Path('kicad_agents/display_model_idc_box_header.py')
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_IDC_BOX_HEADER_DRAWINGS.md')
DRAWING_HASHES = {
    'C5665': '257e4a246b117a4af732b8dde8ed567105d14046ad2a1058e58a205cdcfec9c2',
    'C3406': 'ea32c1e95c0811b6731c95199424de56ade109a3e226ebcfb2bd12affbe4678b',
    'C3405': 'ce3f2a7666262e53fa9d4739e312256712b0c50f0d5c5b11ee67a205f7b23967',
    'C5661': 'cd85580a291258d4013bed5b68c7f39faa17b431c6fc9749feef9befc41a9646',
}
GOLD_LINEAR_RGB = [.58, .37, .115]


def part_id(reference):
    dimensions = geometry.DIMENSIONS[reference]
    pitch = '2_54' if dimensions.pitch == 2.54 else '2'
    return f'electronic_connector_idc_box_header_{pitch}_mm_pitch_through_hole_dual_row_{2 * dimensions.columns}_pin'


def prepare_for(reference):
    dimensions = geometry.DIMENSIONS[reference]
    source = Path('parts_source') / part_id(reference) / 'working.yaml'
    drawing = source.with_name('datasheet.pdf')
    record = yaml.safe_load((renderer.ROOT / source).read_bytes())
    if record.get('part_number_lcsc') != reference:
        raise ValueError(f'Exact IDC catalogue reference changed for {reference}')
    drawing_hash = renderer.digest(renderer.ROOT / drawing)
    if drawing_hash != DRAWING_HASHES[reference]:
        raise ValueError(f'Reviewed IDC drawing changed for {reference}')
    return {
        'schema_version': 1, 'family': 'connector', 'package': f'idc_box_header_{reference.lower()}',
        'model': {
            'relative_path': MODEL.as_posix(), 'sha256': renderer.digest(renderer.ROOT / MODEL),
            'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL.as_posix(),
            'copyright': 'Procedural model generated in this repository',
            'license': 'Project source; procedural display geometry',
            'supplier_reference': reference,
            'expected_bounds_mm': [dimensions.length, dimensions.depth, round(dimensions.height + dimensions.lead, 3)],
            'dimension_tolerance_mm': .015, 'required_roles': ['coating', 'termination'],
        },
        'marking': {
            'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
            'evidence': {'file': EVIDENCE.as_posix(), 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                         'document': drawing.as_posix(), 'document_sha256': drawing_hash,
                         'source_record': source.as_posix(), 'url': f'https://www.lcsc.com/product-detail/{reference}.html'},
            'appearance_status': 'The drawing shows a moulded circuit-one triangle and provides no printed case text.',
        },
        # The studio's planar marking UVs collapse on the vertical shroud walls.
        'disable_bump_for': ['coating', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Drawing-based illustration of the keyed black shroud, circuit-one triangle and square '
                              'gold-coloured contacts. The mould texture and exact material finishes are illustrative.'),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference', choices=geometry.DIMENSIONS)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if args.output.exists() and (not args.output.is_dir() or any(args.output.iterdir())):
        raise FileExistsError(f'Existing output preserved at {args.output}')

    queue = import_module(f'kicad_agents.display_render_idc_box_header_{args.reference.lower()}_queue')
    recipes = json.loads(renderer.RECIPES.read_bytes())
    if recipes.get(queue.PART) != queue.prepare(recipes):
        raise ValueError('Recipe differs from the reviewed candidate')

    model = renderer.ROOT / MODEL
    inputs = {'generator_sha256': model, 'adapter_sha256': Path(__file__), 'queue_sha256': Path(queue.__file__)}
    hashes = {key: renderer.digest(path) for key, path in inputs.items()}

    def locate(relative_path, model_root=None):
        if relative_path != MODEL.as_posix() or model_root is not None:
            raise ValueError('Only the reviewed IDC model is supported')
        return model

    def load(path, specification):
        if path != model or specification.get('sha256') != hashes['generator_sha256']:
            raise ValueError('Procedural model changed')
        return geometry.build(specification['supplier_reference'])

    import mitsuba as mi
    load_scene = mi.load_dict

    def load_with_gold_contacts(scene, *positional, **kwargs):
        contacts = scene['termination']['bsdf']
        if contacts['type'] != 'principled' or contacts['metallic'] != 1:
            raise ValueError('Unexpected IDC contact material')
        contacts['base_color']['value'] = GOLD_LINEAR_RGB
        return load_scene(scene, *positional, **kwargs)

    with patch.object(mi, 'load_dict', load_with_gold_contacts), patch.multiple(
            renderer, locate_model=locate, load_coloured_step=load):
        renderer.generate(queue.PART, output=str(args.output), pixels=args.pixels, samples=args.samples, force=True)

    if any(renderer.digest(path) != hashes[key] for key, path in inputs.items()):
        raise RuntimeError('Model, queue or adapter changed during rendering')
    manifest_path = args.output / 'manifest.json'
    manifest = json.loads(manifest_path.read_bytes())
    if manifest['render']['materials']['termination']['base_color']['value'] != GOLD_LINEAR_RGB:
        raise ValueError('Rendered IDC contact colour differs from the reviewed material')
    manifest['model'].update(hashes)
    fingerprint = manifest['input_fingerprint'] + ''.join(hashes.values())
    manifest['input_fingerprint'] = hashlib.sha256(fingerprint.encode('ascii')).hexdigest()
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
