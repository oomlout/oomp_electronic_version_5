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

    def test_nexperia_sot753_marking_has_pin_one_below_left(self):
        footprint = 'Package_TO_SOT_SMD:SOT-23-5'
        source = self.root / 'config' / 'sot753' / 'working.yaml'
        source.parent.mkdir(parents=True)
        writer = PdfWriter()
        writer.add_blank_page(width=72, height=72)
        writer.add_blank_page(width=72, height=72)
        with source.with_name('datsheet.pdf').open('wb') as stream:
            writer.write(stream)
        ref = self.root / 'parts' / 'reference' / 'working.yaml'
        ref.parent.mkdir()
        ref.write_text(yaml.safe_dump({'kicad': {'machine_solder': footprint}}), encoding='utf-8')
        template = {'family': 'integrated_circuit', 'package': 'sot_23_5',
                    'model': {'relative_path': 'example.step', 'sha256': 'abc',
                              'expected_bounds_mm': [2.8, 2.9, 1.45]},
                    'marking': {'policy': 'verified_literal', 'text': 'old', 'rotation_degrees': 90}}
        part = {'taxonomy_2': 'ic', 'taxonomy_5': 'sot_23_5', 'manufacturer': 'Nexperia',
                'part_number_manufacturer': '74AHC1G125GV,125', 'zcode_part_source': 'config/sot753/working.yaml',
                'kicad': {'machine_solder': footprint},
                'dimensions_mm': {'length': 2.9, 'width': 1.5, 'overall_width_across_leads': 2.75,
                                  'maximum_height': 1.1, 'lead_pitch': .95},
                'package_marking': {'template_part_id': 'reference', 'text': 'A25',
                                    'datasheet_page': 2, 'evidence_note': 'Pin 1 below left'}}
        report = {'models': [{'footprint': footprint, 'file': 'kicad_models/example.step', 'sha256': 'abc'}]}
        recipe = intake_render.intake_recipe(part, report, self.part, {'reference': template})
        self.assertEqual(recipe['marking']['rotation_degrees'], 270)
        self.assertEqual(template['marking']['rotation_degrees'], 90)

    def test_resistor_does_not_inherit_reference_electrical_value(self):
        footprint = 'Resistor_SMD:R_0603_1608Metric'
        source = self.root / 'config' / 'resistor' / 'working.yaml'
        source.parent.mkdir(parents=True)
        source.write_text('evidence: exact-part photo\n', encoding='utf-8')
        ref = self.root / 'parts' / 'reference' / 'working.yaml'
        ref.parent.mkdir()
        ref.write_text(yaml.safe_dump({'taxonomy_2': 'resistor', 'taxonomy_3': '0603',
                                       'kicad': {'machine_solder': footprint}}), encoding='utf-8')
        template = {'family': 'chip_resistor', 'package': '0603_imperial',
                    'model': {'relative_path': 'example.step', 'sha256': 'abc'},
                    'marking': {'policy': 'uniroyal_0603_e96', 'resistance_ohm': 1000,
                                'tolerance_percent': 1}}
        part = {'taxonomy_2': 'resistor', 'taxonomy_3': '0603',
                'zcode_part_source': 'config/resistor/working.yaml',
                'kicad': {'machine_solder': footprint},
                'package_marking': {'template_part_id': 'reference', 'text': '02C',
                                    'photo_url': 'https://example.test/item', 'evidence_note': '02C'}}
        report = {'models': [{'footprint': footprint, 'file': 'kicad_models/example.step', 'sha256': 'abc'}]}
        recipe = intake_render.intake_recipe(part, report, self.part, {'reference': template})
        self.assertEqual(recipe['marking']['text'], '02C')
        self.assertNotIn('resistance_ohm', recipe['marking'])
        self.assertNotIn('tolerance_percent', recipe['marking'])
        self.assertEqual(template['marking']['resistance_ohm'], 1000)

    def test_taj_16_volt_does_not_inherit_10_volt_code(self):
        from helper.render.studio.markings import marking_text
        footprint = 'Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A'
        source = self.root / 'config' / 'taj' / 'working.yaml'
        source.parent.mkdir(parents=True)
        writer = PdfWriter()
        writer.add_blank_page(width=72, height=72)
        with source.with_name('datsheet.pdf').open('wb') as stream:
            writer.write(stream)
        part = {'taxonomy_2': 'capacitor', 'taxonomy_3': '3216_avx_a', 'taxonomy_5': '10_micro_farad',
                'taxonomy_6': '16_volt', 'manufacturer': 'KYOCERA AVX', 'part_number_manufacturer': 'TAJA106K016RNJ',
                'zcode_part_source': 'config/taj/working.yaml', 'kicad': {'machine_solder': footprint},
                'dimensions_mm': {'length': 3.2, 'width': 1.6, 'maximum_height': 1.8},
                'package_marking': {'template_part_id': 'reference', 'text': '106 C', 'datasheet_page': 1,
                                    'evidence_note': 'Illustrative colour and stripe'}}
        ref = self.root / 'parts' / 'reference' / 'working.yaml'
        ref.parent.mkdir()
        ref.write_text(yaml.safe_dump(dict(part, taxonomy_6='10_volt')), encoding='utf-8')
        recipes = {'reference': {'family': 'tantalum_capacitor', 'package': 'tantalum_3216_avx_a',
                   'model': {'relative_path': 'example.step', 'sha256': 'abc', 'expected_bounds_mm': [3.2, 1.6, 1.8]},
                   'marking': {'policy': 'avx_taj_illustrative', 'rated_voltage_v': '10'}}}
        self.report['models'][0].update(footprint=footprint, sha256='abc')
        recipe = intake_render.intake_recipe(part, self.report, self.part, recipes)
        self.assertEqual(marking_text(recipe['marking']), '106 C')
        self.assertEqual(recipes['reference']['marking']['rated_voltage_v'], '10')
        part['package_marking']['text'] = '106 A'
        with self.assertRaisesRegex(ValueError, 'Unsupported package'):
            intake_render.intake_recipe(part, self.report, self.part, recipes)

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

    def test_detailed_intake_reuses_verified_final_on_retry(self):
        def verify(extras, recipes_override):
            self.assertIn(self.part.name, recipes_override)
            extras[self.part.name]['display_render'] = {'marking': '117-5'}
        with patch.object(intake_render, 'intake_recipe', return_value={'family': 'integrated_circuit'}), patch(
                'working_oomp_populate_display_render.apply_extras', side_effect=verify), patch.object(
                intake_render.subprocess, 'run', side_effect=AssertionError('valid final should be reused')):
            self.assertEqual(intake_render.run({}, self.report, self.part)['status'], 'detailed')

    def test_unmarked_mlcc_uses_selected_height_and_identity(self):
        template_id = 'electronic_capacitor_1210_reference'
        reference = self.root / 'parts' / template_id / 'working.yaml'
        reference.parent.mkdir(parents=True)
        reference.write_text('taxonomy_2: capacitor\n')
        evidence = self.root / 'config/zcode_part_details/example/working.yaml'
        evidence.parent.mkdir(parents=True)
        evidence.write_text('evidence: exact-part photo\n')
        footprint = 'Capacitor_SMD:C_1210_3225Metric'
        template = {'family': 'chip_capacitor', 'package': '1210_imperial_3225_metric',
                    'model': {'relative_path': 'c.step', 'sha256': 'abc',
                              'expected_bounds_mm': [3.2, 2.5, 2.5], 'display_scale_xyz': [1, 1, .64]},
                    'marking': {'policy': 'unmarked_illustration'}}
        part = {'taxonomy_2': 'capacitor', 'taxonomy_3': '1210', 'manufacturer': 'KEMET',
                'dimensions_mm': {'length': 3.2, 'width': 2.5, 'height': 2.5},
                'zcode_part_source': evidence.relative_to(self.root).as_posix(),
                'kicad': {'machine_solder': footprint},
                'package_marking': {'text': '', 'template_part_id': template_id,
                                    'photo_url': 'https://example.test/item', 'evidence_note': 'Unmarked package.'}}
        report = {'models': [{'file': 'kicad_models/c.step', 'sha256': 'abc', 'footprint': footprint}]}
        recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(recipe['model']['display_scale_xyz'], [1, 1, 1])
        self.assertEqual(recipe['represented_manufacturer'], 'KEMET')
        self.assertEqual(recipe['marking']['policy'], 'unmarked_illustration')
        self.assertEqual(recipe['marking']['text'], '')
        part['dimensions_mm']['width'] = 1.6
        with self.assertRaisesRegex(ValueError, 'matching length and width'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})

    def test_0805_unmarked_mlcc_requires_matching_model_and_dimensions(self):
        template_id = 'electronic_capacitor_0805_reference'
        reference = self.root / 'parts' / template_id / 'working.yaml'
        reference.parent.mkdir(parents=True)
        reference.write_text('taxonomy_2: capacitor\n')
        source = self.root / 'config/zcode_part_details' / self.part.name
        source.mkdir(parents=True)
        writer = PdfWriter(); writer.add_blank_page(width=72, height=72)
        with (source / 'datsheet.pdf').open('wb') as pdf: writer.write(pdf)
        footprint = 'Capacitor_SMD:C_0805_2012Metric'
        template = {'family': 'chip_capacitor', 'package': '0805_imperial_2012_metric',
                    'model': {'relative_path': 'c.step', 'sha256': 'abc',
                              'expected_bounds_mm': [2., 1.25, 1.25]},
                    'marking': {'policy': 'unmarked_illustration'}}
        part = {'taxonomy_2': 'capacitor', 'taxonomy_3': '0805',
                'dimensions_mm': {'length': 2., 'width': 1.25, 'height': .78},
                'kicad': {'machine_solder': footprint},
                'zcode_part_source': 'config/zcode_part_details/electronic_test/working.yaml',
                'package_marking': {'text': '', 'datasheet_page': 1, 'evidence_note': 'Unmarked',
                                    'template_part_id': template_id}}
        report = {'models': [{'footprint': footprint, 'file': 'kicad_models/c.step', 'sha256': 'abc'}]}
        recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(recipe['marking']['text'], '')
        self.assertEqual(recipe['model']['display_scale_xyz'], [1., 1., .78 / 1.25])
        report['models'][0]['sha256'] = 'wrong'
        with self.assertRaisesRegex(ValueError, 'model'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})
        report['models'][0]['sha256'] = 'abc'
        footprint_0402 = 'Capacitor_SMD:C_0402_1005Metric'
        template['package'] = '0402_imperial_1005_metric'
        template['model']['expected_bounds_mm'] = [1., .5, .5]
        part['taxonomy_3'] = '0402'
        part['dimensions_mm'] = {'length': 1., 'width': .5, 'height': .5}
        part['kicad']['machine_solder'] = footprint_0402
        report['models'][0]['footprint'] = footprint_0402
        recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(recipe['marking']['text'], '')
        self.assertEqual(recipe['model']['display_scale_xyz'], [1., 1., 1.])
        part['kicad']['machine_solder'] = 'Capacitor_SMD:C_0805_2012Metric'
        with self.assertRaisesRegex(ValueError, 'Unsupported package'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})

    def test_marking_recipe_requires_matching_package_model_and_pdf_page(self):
        template_id = 'electronic_resistor_array_example'
        template_dir = self.root / 'parts' / template_id
        template_dir.mkdir(parents=True)
        reference = {'taxonomy_2': 'resistor_array', 'taxonomy_3': '4_x_0603_convex', 'taxonomy_5': '8_pin'}
        (template_dir / 'working.yaml').write_text(yaml.safe_dump(reference), encoding='utf-8')
        template = {'family': 'chip_resistor_array', 'model': {'relative_path': 'example.step', 'sha256': 'abc'},
                    'marking': {'policy': 'verified_literal', 'text': 'old', 'underline': True}}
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
        self.assertNotIn('underline', recipe['marking'])
        part.update(manufacturer='YAGEO', part_number_manufacturer='YC164-JR-0733RL',
                    dimensions_mm={'length': 3.2, 'width': 1.6, 'height': .6})
        template['model']['expected_bounds_mm'] = [1.6, 3.2, .5]
        scaled = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(scaled['model']['display_scale_xyz'], [1., 1., 1.2])
        part['dimensions_mm']['width'] = 1.5
        with self.assertRaisesRegex(ValueError, 'matching package dimensions'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})
        part['dimensions_mm']['width'] = 1.6
        part['package_marking']['underline_character'] = 0
        self.assertEqual(template['marking']['text'], 'old')
        part['package_marking']['datasheet_page'] = 2
        with self.assertRaisesRegex(ValueError, 'page'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})
        part['package_marking']['datasheet_page'] = 1
        secondary = source / 'marking_specification.pdf'
        writer = PdfWriter(); writer.add_blank_page(width=72, height=72); writer.add_blank_page(width=72, height=72)
        with secondary.open('wb') as pdf: writer.write(pdf)
        part['package_marking']['evidence_pdf'] = secondary.name
        part['package_marking']['datasheet_page'] = 2
        secondary_recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(secondary_recipe['marking']['evidence']['page'], 2)
        self.assertEqual(secondary_recipe['marking']['evidence']['sha256'], hashlib.sha256(secondary.read_bytes()).hexdigest())
        self.assertTrue(secondary_recipe['marking']['evidence']['file'].endswith('/marking_specification.pdf'))
        part['package_marking']['evidence_pdf'] = '../datsheet.pdf'
        with self.assertRaisesRegex(ValueError, 'beside'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})
        part['package_marking'].pop('evidence_pdf')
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
        self.assertEqual(recipe['marking']['underline_character'], 0)
        self.assertEqual(recipe['marking']['evidence']['sha256'], hashlib.sha256(source_record.read_bytes()).hexdigest())
        self.assertIn('reference-only', recipe['marking']['appearance_status'])

    def test_large_resistor_render_scales_to_sourced_nominal_dimensions(self):
        source = self.root / 'config/zcode_part_details' / self.part.name
        source.mkdir(parents=True)
        writer = PdfWriter(); writer.add_blank_page(width=72, height=72)
        with (source / 'datsheet.pdf').open('wb') as pdf: writer.write(pdf)
        for size, metric, bounds, dimensions in [('0805', '2012', [2.0, 1.2, .45], [2.0, 1.25, .5]),
                                                    ('1206', '3216', [3.2, 1.6, .55], [3.1, 1.6, .55])]:
            with self.subTest(size=size):
                template_id = 'reference_' + size
                footprint = f'Resistor_SMD:R_{size}_{metric}Metric'
                template_dir = self.root / 'parts' / template_id
                template_dir.mkdir(parents=True)
                reference = {'taxonomy_2': 'resistor', 'taxonomy_3': size, 'taxonomy_5': '',
                             'kicad': {'machine_solder': footprint}}
                (template_dir / 'working.yaml').write_text(yaml.safe_dump(reference), encoding='utf-8')
                template = {'family': 'chip_resistor', 'package': size + '_imperial',
                            'model': {'relative_path': 'example.step', 'sha256': 'abc', 'expected_bounds_mm': bounds},
                            'marking': {'policy': 'verified_literal', 'text': 'old'}}
                part = dict(reference, manufacturer='YAGEO', part_number_manufacturer='example',
                            dimensions_mm=dict(zip(('length', 'width', 'height'), dimensions)),
                            zcode_part_source='config/zcode_part_details/electronic_test/working.yaml',
                            package_marking={'text': 'R220', 'datasheet_page': 1, 'evidence_note': 'Marking table',
                                             'template_part_id': template_id})
                report = {'models': [{'footprint': footprint, 'file': 'kicad_models/example.step', 'sha256': 'abc'}]}
                recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
                for actual, target in zip(recipe['model']['display_scale_xyz'],
                                          [a / b for a, b in zip(dimensions, bounds)]):
                    self.assertAlmostEqual(actual, target)
                self.assertEqual(recipe['marking']['text'], 'R220')
                part['dimensions_mm']['length'] = 10
                with self.assertRaisesRegex(ValueError, 'dimensions'):
                    intake_render.intake_recipe(part, report, self.part, {template_id: template})

    def test_charger_fixed_code_requires_exact_identity_geometry_and_model(self):
        template_id = 'reviewed_sot23_5'
        footprint = 'Package_TO_SOT_SMD:SOT-23-5'
        reference = self.root / 'parts' / template_id / 'working.yaml'
        reference.parent.mkdir(parents=True)
        reference.write_text(yaml.safe_dump({'kicad': {'machine_solder': footprint}}), encoding='utf-8')
        source = self.root / 'config' / 'charger'
        source.mkdir(parents=True)
        (source / 'working.yaml').write_text('source: manufacturer\n', encoding='utf-8')
        writer = PdfWriter()
        for _ in range(19): writer.add_blank_page(width=72, height=72)
        with (source / 'datsheet.pdf').open('wb') as pdf: writer.write(pdf)
        template = {'family': 'integrated_circuit', 'package': 'sot_23_5',
                    'model': {'relative_path': 'example.step', 'sha256': 'abc', 'expected_bounds_mm': [2.8, 2.9, 1.55]},
                    'marking': {'policy': 'verified_literal', 'text': 'old'}}
        part = {'manufacturer': 'Microchip Technology', 'part_number_manufacturer': 'MCP73831T-2ACI/OT',
                'taxonomy_2': 'ic', 'taxonomy_3': 'power_management', 'taxonomy_5': 'sot_23_5',
                'zcode_part_source': 'config/charger/working.yaml', 'kicad': {'machine_solder': footprint},
                'dimensions_mm': {'length': 2.9, 'width': 1.6, 'overall_width_across_leads': 2.8,
                                  'maximum_height': 1.45, 'lead_pitch': .95},
                'package_marking': {'template_part_id': template_id, 'text': 'KD', 'datasheet_page': 19,
                                    'evidence_note': 'KD fixed; variable trace code omitted'}}
        report = {'models': [{'footprint': footprint, 'file': 'kicad_models/example.step', 'sha256': 'abc'}]}
        recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(recipe['marking']['policy'], 'illustrative_literal')
        self.assertEqual(recipe['marking']['text'], 'KD')
        self.assertAlmostEqual(recipe['model']['display_scale_xyz'][2], 1.45 / 1.55)
        self.assertIn('omitted', recipe['marking']['appearance_status'])
        part['dimensions_mm']['length'] = 3.2
        with self.assertRaisesRegex(ValueError, 'dimensions'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})
        part['dimensions_mm']['length'] = 2.9
        report['models'][0]['sha256'] = 'different'
        with self.assertRaisesRegex(ValueError, 'model'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})
        report['models'][0]['sha256'] = 'abc'
        part['part_number_manufacturer'] = 'other'
        with self.assertRaisesRegex(ValueError, 'Unsupported package'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})

        part['part_number_manufacturer'] = 'MIC5225-3.3YM5-TR'
        part['package_marking'].update(text='QT33', datasheet_page=2, evidence_note='Underline QT only')
        recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(recipe['marking']['text'], 'QT33')
        self.assertEqual(recipe['marking']['underline_prefix'], 2)
        part['package_marking']['text'] = 'QT18'
        with self.assertRaisesRegex(ValueError, 'Unsupported package'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})

    def test_diodes_mosfet_fixed_codes_require_identity_geometry_and_model(self):
        template_id = 'reviewed_sot23_3'
        footprint = 'Package_TO_SOT_SMD:SOT-23'
        reference = self.root / 'parts' / template_id / 'working.yaml'
        reference.parent.mkdir(parents=True)
        reference.write_text(yaml.safe_dump({'kicad': {'machine_solder': footprint}}), encoding='utf-8')
        source = self.root / 'config' / 'mosfet'
        source.mkdir(parents=True)
        (source / 'working.yaml').write_text('source: manufacturer\n', encoding='utf-8')
        writer = PdfWriter(); writer.add_blank_page(width=72, height=72)
        with (source / 'datsheet.pdf').open('wb') as pdf: writer.write(pdf)
        template = {'family': 'integrated_circuit', 'package': 'sot_23_3',
                    'model': {'relative_path': 'example.step', 'sha256': 'abc', 'expected_bounds_mm': [2.5, 3.0, 1.2]},
                    'marking': {'policy': 'verified_literal', 'text': 'old'}}
        report = {'models': [{'footprint': footprint, 'file': 'kicad_models/example.step', 'sha256': 'abc'}]}
        for mpn, code, height in [('DMG2305UX-7', '23X', 1.15), ('DMG2307L-7', 'G24', 1.1), ('DMG3415U-7', '34P', 1.1)]:
            with self.subTest(mpn=mpn):
                part = {'manufacturer': 'Diodes Incorporated', 'part_number_manufacturer': mpn,
                        'taxonomy_2': 'transistor', 'taxonomy_3': 'sot_23',
                        'zcode_part_source': 'config/mosfet/working.yaml', 'kicad': {'machine_solder': footprint},
                        'dimensions_mm': {'length': 2.9, 'width': 1.3, 'overall_width_across_leads': 2.4,
                                          'maximum_height': height, 'lead_pitch': .915},
                        'package_marking': {'template_part_id': template_id, 'text': code, 'datasheet_page': 1,
                                            'evidence_note': 'Fixed code; variable date omitted'}}
                recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
                self.assertEqual(recipe['marking']['policy'], 'illustrative_literal')
                self.assertEqual(recipe['marking']['text'], code)
                self.assertIn('omitted', recipe['marking']['appearance_status'])
                self.assertAlmostEqual(recipe['model']['display_scale_xyz'][2], height / 1.2)
                part['dimensions_mm']['length'] = 3.2
                with self.assertRaisesRegex(ValueError, 'dimensions'):
                    intake_render.intake_recipe(part, report, self.part, {template_id: template})
                part['dimensions_mm']['length'] = 2.9
                report['models'][0]['sha256'] = 'wrong'
                with self.assertRaisesRegex(ValueError, 'model'):
                    intake_render.intake_recipe(part, report, self.part, {template_id: template})
                report['models'][0]['sha256'] = 'abc'
                part['package_marking']['text'] = 'wrong'
                with self.assertRaisesRegex(ValueError, 'Unsupported package'):
                    intake_render.intake_recipe(part, report, self.part, {template_id: template})

    def test_marked_0603_resistor_requires_reviewed_footprint_and_model(self):
        template_id = 'electronic_resistor_0603_reference'
        footprint = 'Resistor_SMD:R_0603_1608Metric'
        template_dir = self.root / 'parts' / template_id
        template_dir.mkdir(parents=True)
        reference = {'taxonomy_2': 'resistor', 'taxonomy_3': '0603', 'taxonomy_5': '',
                     'kicad': {'machine_solder': footprint}}
        (template_dir / 'working.yaml').write_text(yaml.safe_dump(reference), encoding='utf-8')
        source = self.root / 'config/zcode_part_details' / self.part.name
        source.mkdir(parents=True)
        writer = PdfWriter(); writer.add_blank_page(width=72, height=72)
        with (source / 'datsheet.pdf').open('wb') as pdf: writer.write(pdf)
        template = {'family': 'chip_resistor', 'package': '0603_imperial',
                    'model': {'relative_path': 'example.step', 'sha256': 'abc'},
                    'marking': {'policy': 'verified_literal', 'text': 'old'}}
        part = dict(reference, manufacturer='YAGEO', part_number_manufacturer='example',
                    zcode_part_source='config/zcode_part_details/electronic_test/working.yaml',
                    package_marking={'text': '241', 'datasheet_page': 1, 'evidence_note': 'Marking table',
                                     'template_part_id': template_id})
        report = {'models': [{'footprint': footprint, 'file': 'kicad_models/example.step', 'sha256': 'abc'}]}
        recipe = intake_render.intake_recipe(part, report, self.part, {template_id: template})
        self.assertEqual(recipe['marking']['text'], '241')
        self.assertEqual(recipe['represented_manufacturer'], 'YAGEO')
        template['package'] = '0603_imperial_1608_metric'
        self.assertEqual(intake_render.intake_recipe(part, report, self.part, {template_id: template})['marking']['text'], '241')
        report['models'][0]['sha256'] = 'wrong'
        with self.assertRaisesRegex(ValueError, 'model'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})
        part['kicad'] = {'machine_solder': 'Resistor_SMD:Other'}
        with self.assertRaisesRegex(ValueError, 'Unsupported package'):
            intake_render.intake_recipe(part, report, self.part, {template_id: template})


if __name__ == '__main__': unittest.main()
