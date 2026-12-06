import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import yaml
from pypdf import PdfWriter

from kicad_agents import intake_render


class IntakeRenderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.part = self.root / 'parts' / 'electronic_test'
        self.model = self.part / 'data/kicad_models/example.step'
        self.model.parent.mkdir(parents=True)
        self.model.write_bytes(b'ISO-10303-21; sample')
        self.report = {'models': [{'file': 'kicad_models/example.step'}]}
        self.recipes = self.root / 'source_file/display_render/recipes.json'
        self.recipes.parent.mkdir(parents=True)
        self.recipes.write_text('{}', encoding='utf-8')
        self.root_patch = patch.object(intake_render, 'ROOT', self.root)
        self.root_patch.start()

    def tearDown(self):
        self.root_patch.stop()
        self.temp.cleanup()

    def test_no_step_is_not_fabricated(self):
        self.assertEqual(intake_render.run({}, {'models': []}, self.part)['status'], 'no_step_model')

    def test_path_outside_part_is_rejected(self):
        with self.assertRaises(ValueError):
            intake_render.run({}, {'models': [{'file': '../escape.step'}]}, self.part)

    def test_existing_detailed_model_wins(self):
        result = intake_render.run({'model_3d': {'render': 'detailed.png'}}, self.report, self.part)
        self.assertEqual(result['status'], 'detailed_existing')
        self.assertFalse((self.part / 'data/intake_render').exists())

    def test_existing_valid_placeholder_is_reused(self):
        part = {'part_number_manufacturer': 'example'}
        folder = self.part / 'data/intake_render'
        folder.mkdir()
        files = ['render.png', 'preview.webp', 'scene.blend']
        for name in files:
            (folder / name).write_bytes(name.encode())
        input_hash = hashlib.sha256(self.model.read_bytes() + b'example' + b'[]' +
            Path(intake_render.__file__).read_bytes() +
            (intake_render.AGENTS / 'intake_step_mesh.py').read_bytes() +
            (intake_render.AGENTS / 'intake_blender_scene.py').read_bytes()).hexdigest()
        manifest = {'input_sha256': input_hash, 'artifacts': {
            name: hashlib.sha256((folder / name).read_bytes()).hexdigest() for name in files}}
        (folder / 'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')
        with patch.object(intake_render.subprocess, 'run', side_effect=AssertionError('must use cache')):
            self.assertEqual(intake_render.run(part, self.report, self.part)['status'], 'placeholder')

    def test_detailed_recipe_is_generated_before_placeholder(self):
        self.recipes.write_text(json.dumps({'electronic_test': {'family': 'chip_resistor'}}), encoding='utf-8')
        def advertise(extras):
            extras['electronic_test']['display_render'] = {'image': 'data/display_render/render.png'}
        part = {}
        with patch.object(intake_render.subprocess, 'run') as run, patch(
                'working_oomp_populate_display_render.apply_extras', side_effect=advertise):
            result = intake_render.run(part, self.report, self.part)
        self.assertEqual(result['status'], 'detailed')
        self.assertIn('kicad_agents.display_render', run.call_args.args[0])
        self.assertFalse((self.part / 'data/intake_render').exists())

    def test_placement_is_applied_to_vertices(self):
        mesh = self.root / 'mesh.json'
        mesh.write_text(json.dumps([{'vertices': [[1, 0, 0]], 'triangles': []}]), encoding='utf-8')
        intake_render.apply_placement(mesh, ['(scale (xyz 2 1 1))', '(rotate (xyz 0 0 90))', '(offset (xyz 1 2 3))'])
        point = json.loads(mesh.read_text(encoding='utf-8'))[0]['vertices'][0]
        for actual, expected in zip(point, [1, 4, 3]): self.assertAlmostEqual(actual, expected)

    def test_marking_recipe_requires_matching_package_model_and_pdf_page(self):
        template_id = 'electronic_resistor_array_example'
        template_dir = self.root / 'parts' / template_id
        template_dir.mkdir(parents=True)
        reference = {'taxonomy_2': 'resistor_array', 'taxonomy_3': '4_x_0603_convex', 'taxonomy_5': '8_pin'}
        (template_dir / 'working.yaml').write_text(yaml.safe_dump(reference), encoding='utf-8')
        template = {'family': 'chip_resistor_array', 'model': {'relative_path': 'example.step', 'sha256': 'abc'},
                    'marking': {'policy': 'verified_literal', 'text': 'old'}}
        source = self.root / 'config/zcode_part_details' / self.part.name
        source.mkdir(parents=True)
        writer = PdfWriter(); writer.add_blank_page(width=72, height=72)
        with (source / 'datsheet.pdf').open('wb') as pdf: writer.write(pdf)
        part = dict(reference, zcode_part_source='config/zcode_part_details/electronic_test/working.yaml',
                    kicad={'machine_solder': 'Lib:Footprint'}, package_marking={
                        'text': '123', 'datasheet_page': 1, 'evidence_note': 'Test evidence',
                        'template_part_id': template_id})
        report = {'models': [{'footprint': 'Lib:Footprint', 'file': 'kicad_models/example.step', 'sha256': 'abc'}]}
        recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(recipe['marking']['text'], '123')
        self.assertEqual(template['marking']['text'], 'old')
        part['package_marking']['datasheet_page'] = 2
        with self.assertRaisesRegex(ValueError, 'page'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})
        part['package_marking']['datasheet_page'] = 1
        report['models'][0]['sha256'] = 'different'
        with self.assertRaisesRegex(ValueError, 'model'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})
        report['models'][0]['sha256'] = 'abc'
        source_record = source / 'working.yaml'
        source_record.write_text('source: photo evidence\n', encoding='utf-8')
        part['package_marking'].pop('datasheet_page')
        part['package_marking']['photo_url'] = 'https://example.test/reference.jpg'
        recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(recipe['marking']['evidence']['url'], 'https://example.test/reference.jpg')
        self.assertEqual(recipe['marking']['evidence']['sha256'], hashlib.sha256(source_record.read_bytes()).hexdigest())
        self.assertIn('reference-only', recipe['marking']['appearance_status'])


if __name__ == '__main__': unittest.main()
