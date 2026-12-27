import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from kicad_agents import mat_render_action as mat
from kicad_agents import readme_action
from kicad_agents.part_file_table import file_table
from working_oomp import add_part_build_actions


class MatRenderTests(unittest.TestCase):
    def test_texture_hook_compatibility_only_reuses_unaffected_packages(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in mat.OUTPUTS:
                (folder / name).write_bytes(name.encode())
            for adapter, old_package, accepted in (
                    (False, True, True), (True, True, False),
                    (False, False, True), (True, False, True)):
                model = {'actual_bounds_mm': [2, 3, 4]}
                if adapter:
                    model['adapter_sha256'] = 'a' * 64
                (folder / 'manifest.json').write_text(json.dumps({
                    'model': model, 'recipe': {'family': 'example'},
                }))
                previous = mat.inputs(folder)
                previous['mat_render_action.py'] = mat.PREVIOUS_TEXTURE_HOOK_ACTION
                if old_package:
                    previous['mat_package.py'] = mat.PREVIOUS_TEXTURE_HOOK_PACKAGE
                (folder / 'mat_manifest.json').write_text(json.dumps({
                    'inputs': previous, 'artifacts': {
                        name: mat.digest(folder / name) for name in mat.OUTPUTS}}))
                self.assertEqual(mat.current(folder), accepted)
            (folder / 'mat.png').write_bytes(b'changed')
            self.assertFalse(mat.current(folder))

    def test_reviewed_render_is_scheduled_in_normal_build(self):
        part = {'name': 'electronic_example', 'display_render': {'image': 'data/display_render/render.png'}}
        add_part_build_actions(part, 0)
        action = part['oomlout_ai_roboclick_1']
        self.assertEqual(action['actions'][0]['file_python'], 'kicad_agents/mat_render_action.py')
        self.assertEqual(action['file_test'], '')

    def test_changed_inputs_or_incomplete_images_invalidate_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in ('manifest.json', *mat.OUTPUTS):
                (folder / name).write_bytes(name.encode())
            (folder / 'manifest.json').write_text(json.dumps({
                'model': {'actual_bounds_mm': [2, 3, 4]},
                'recipe': {'family': 'example'},
            }))
            manifest = {'inputs': mat.inputs(folder),
                        'artifacts': {name: mat.digest(folder / name) for name in mat.OUTPUTS}}
            (folder / 'mat_manifest.json').write_text(json.dumps(manifest))
            self.assertTrue(mat.current(folder))
            with patch.object(mat, 'inputs', return_value={}):
                self.assertFalse(mat.current(folder))
            (folder / 'mat_preview.webp').unlink()
            self.assertFalse(mat.current(folder))

    def test_large_mat_selection_uses_placed_footprint(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            def select(bounds, recipe):
                (folder / 'manifest.json').write_text(json.dumps({
                    'model': {'actual_bounds_mm': bounds}, 'recipe': recipe,
                }))
                return mat.needs_large_mat(folder)
            self.assertFalse(select([10, 58, 5], {'family': 'connector'}))
            self.assertTrue(select([10, 58.42, 5], {'family': 'connector'}))
            self.assertFalse(select([58.6, 2, 2], {'family': 'diode'}))
            self.assertTrue(select([10, 60, 5], {'family': 'connector'}))
            self.assertTrue(select([10, 60.96, 5], {'family': 'connector'}))
            self.assertTrue(select([10, 70, 5], {'family': 'connector'}))
            self.assertTrue(select([10, 71, 5], {'family': 'connector'}))
            self.assertTrue(select([5, 10, 71], {'family': 'led', 'package': 'radial_5mm'}))
            self.assertFalse(select([5, 10, 71], {'family': 'connector'}))

    def test_selection_change_invalidates_old_small_mat_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in mat.OUTPUTS:
                (folder / name).write_bytes(name.encode())
            for length, is_current in ((58, True), (58.42, False), (63.5, False), (80, True)):
                (folder / 'manifest.json').write_text(json.dumps({
                    'model': {'actual_bounds_mm': [10, length, 5]},
                    'recipe': {'family': 'connector'},
                }))
                previous = mat.inputs(folder)
                if 58 < length <= 70:
                    previous.pop(mat.LARGE_BLENDER_SCRIPT.name)
                previous['mat_render_action.py'] = mat.PREVIOUS_SELECTION_ACTION
                manifest = {'inputs': previous, 'artifacts': {
                    name: mat.digest(folder / name) for name in mat.OUTPUTS}}
                (folder / 'mat_manifest.json').write_text(json.dumps(manifest))
                self.assertEqual(mat.current(folder), is_current)

    def test_clearance_change_preserves_unaffected_previous_mats(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in mat.OUTPUTS:
                (folder / name).write_bytes(name.encode())
            for family, is_current in (('connector', False), ('diode', True)):
                (folder / 'manifest.json').write_text(json.dumps({
                    'model': {'actual_bounds_mm': [58.6, 2, 2]},
                    'recipe': {'family': family},
                }))
                previous = mat.inputs(folder)
                previous.pop(mat.LARGE_BLENDER_SCRIPT.name, None)
                previous['mat_render_action.py'] = mat.PREVIOUS_CLEARANCE_ACTION
                (folder / 'mat_manifest.json').write_text(json.dumps({
                    'inputs': previous, 'artifacts': {
                        name: mat.digest(folder / name) for name in mat.OUTPUTS}}))
                self.assertEqual(mat.current(folder), is_current)

    def test_previous_reviewed_mats_remain_valid(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / 'manifest.json').write_text(json.dumps({
                'model': {'actual_bounds_mm': [10, 80, 5]},
                'recipe': {'family': 'connector'},
            }))
            for name in mat.OUTPUTS:
                (folder / name).write_bytes(name.encode())
            previous = mat.inputs(folder)
            previous.pop(mat.LARGE_BLENDER_SCRIPT.name)
            previous['mat_render_action.py'] = mat.PREVIOUS_ACTION
            manifest = {'inputs': previous,
                        'artifacts': {name: mat.digest(folder / name) for name in mat.OUTPUTS}}
            (folder / 'mat_manifest.json').write_text(json.dumps(manifest))
            self.assertTrue(mat.current(folder))
            (folder / 'mat.png').write_bytes(b'changed')
            self.assertFalse(mat.current(folder))

    def test_archive_loader_fix_preserves_reviewed_mats_but_not_changed_images(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / 'manifest.json').write_text(json.dumps({
                'model': {'actual_bounds_mm': [2, 3, 4]}, 'recipe': {'family': 'example'},
            }))
            for name in mat.OUTPUTS:
                (folder / name).write_bytes(name.encode())
            previous = mat.inputs(folder)
            previous['mat_render_action.py'] = mat.PREVIOUS_ARCHIVE_ACTION
            previous['mat_package.py'] = mat.PREVIOUS_ARCHIVE_PACKAGE_SCRIPT
            manifest = {'inputs': previous,
                        'artifacts': {name: mat.digest(folder / name) for name in mat.OUTPUTS}}
            (folder / 'mat_manifest.json').write_text(json.dumps(manifest))
            self.assertTrue(mat.current(folder))
            (folder / 'mat.png').write_bytes(b'changed')
            self.assertFalse(mat.current(folder))

    def test_new_package_support_preserves_previously_reviewed_packages(self):
        cases = (
            ('old_model.step', mat.PREVIOUS_PACKAGE_ACTION, mat.PREVIOUS_PACKAGE_SCRIPT, True),
            (mat.JST_PH_SIDE_MODEL, mat.PREVIOUS_PACKAGE_ACTION, mat.PREVIOUS_PACKAGE_SCRIPT, False),
            (mat.JST_PH_SIDE_MODEL, mat.PREVIOUS_4UCON_PACKAGE_ACTION, mat.PREVIOUS_4UCON_PACKAGE_SCRIPT, True),
            (mat.TERMINAL_4UCON_MODEL, mat.PREVIOUS_4UCON_PACKAGE_ACTION, mat.PREVIOUS_4UCON_PACKAGE_SCRIPT, False),
        )
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in mat.OUTPUTS:
                (folder / name).write_bytes(name.encode())
            for model, action_hash, package_hash, is_current in cases:
                (folder / 'manifest.json').write_text(json.dumps({
                    'model': {'actual_bounds_mm': [7.9, 8.6, 5.5]},
                    'recipe': {'family': 'connector', 'model': {'relative_path': model}},
                }))
                previous = mat.inputs(folder)
                previous['mat_render_action.py'] = action_hash
                previous[mat.PACKAGE_SCRIPT.name] = package_hash
                (folder / 'mat_manifest.json').write_text(json.dumps({
                    'inputs': previous, 'artifacts': {
                        name: mat.digest(folder / name) for name in mat.OUTPUTS}}))
                self.assertEqual(mat.current(folder), is_current)

    def test_wide_connector_framing_depends_on_model_and_extent(self):
        top_model = 'kicad_agents/display_model_jst_ph_sm4_top.py'
        cases = ((19.95, top_model, mat.BLENDER_SCRIPT),
                 (21.95, top_model, mat.JST_PH_BLENDER_SCRIPT),
                 (35.95, top_model, mat.JST_PH_BLENDER_SCRIPT),
                 (19.90, mat.JST_PH_SIDE_MODEL, mat.BLENDER_SCRIPT),
                 (21.90, mat.JST_PH_SIDE_MODEL, mat.WIDE_CONNECTOR_BLENDER_SCRIPT),
                 (21.00, mat.TERMINAL_4UCON_MODEL, mat.BLENDER_SCRIPT),
                 (26.00, mat.TERMINAL_4UCON_MODEL, mat.WIDE_CONNECTOR_BLENDER_SCRIPT),
                 (35.95, 'another_model.py', mat.BLENDER_SCRIPT))
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in mat.OUTPUTS:
                (folder / name).write_bytes(name.encode())
            artifacts = {name: mat.digest(folder / name) for name in mat.OUTPUTS}
            for width, model, renderer in cases:
                with self.subTest(width=width, model=model):
                    (folder / 'manifest.json').write_text(json.dumps({
                        'model': {'actual_bounds_mm': [width, 7.0, 6.6]},
                        'recipe': {'family': 'connector', 'model': {'relative_path': model}},
                    }))
                    self.assertEqual(mat.renderer_for(folder), renderer)
                    previous = mat.inputs(folder)
                    previous.pop(renderer.name, None)
                    previous[mat.BLENDER_SCRIPT.name] = mat.digest(mat.BLENDER_SCRIPT)
                    previous['mat_render_action.py'] = mat.PREVIOUS_JST_FRAMING_ACTION
                    (folder / 'mat_manifest.json').write_text(json.dumps({
                        'inputs': previous, 'artifacts': artifacts,
                    }))
                    self.assertEqual(mat.current(folder), renderer == mat.BLENDER_SCRIPT)

    def test_previous_tight_crops_keep_the_standard_mat_renderer(self):
        cases = (
            ('electronic_diode_bridge_rectifier_db_example', 'diode', 8.3, 30),
            ('electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_8_pin',
             'connector', 20.32, 42),
        )
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in mat.OUTPUTS:
                (folder / name).write_bytes(name.encode())
            for part_id, family, length, field in cases:
                with self.subTest(part=part_id, field=field):
                    (folder / 'manifest.json').write_text(json.dumps({
                        'part_id': part_id,
                        'model': {'actual_bounds_mm': [3, length, 4]},
                        'recipe': {'family': family},
                    }))
                    self.assertEqual(mat.renderer_for(folder), mat.BLENDER_SCRIPT)
                    expected = mat.inputs(folder)
                    expected['mat_render_action.py'] = mat.PREVIOUS_FRAMING_ACTION
                    (folder / 'mat_manifest.json').write_text(json.dumps({
                        'inputs': expected, 'view': {'field_mm': field},
                        'artifacts': {name: mat.digest(folder / name) for name in mat.OUTPUTS},
                    }))
                    self.assertTrue(mat.current(folder))

    def test_readme_heroes_and_plain_closeup(self):
        part = {'name_short': 'Part', 'part_page': {'main_image': {}, 'diagrams': []},
                'display_render': {'image': 'data/display_render/render.png'},
                'model_3d': {}}
        for name in (readme_action.HEADER_TEMPLATE, readme_action.COMPONENT_TEMPLATE):
            with self.subTest(name=name):
                template = readme_action._template(name)
                plain = template.render(p=part).split('![')[1].splitlines()[0]
                self.assertIn('](data/display_render/render.png)', plain)
                rendered = template.render(p={**part, 'mat_render_file': 'data/display_render/mat.png'})
                self.assertIn('](data/display_render/mat.png)', rendered.split('![')[1].splitlines()[0])
                self.assertIn('[Plain studio close-up](data/display_render/render.png)', rendered)

    def test_preview_and_original_share_one_file_table_row(self):
        directory = 'data/display_render/'
        table = file_table({directory + name for name in (*mat.OUTPUTS, 'render.png', 'preview.webp')})
        self.assertLess(table.index('Measuring-mat render'), table.index('Studio render'))
        row = next(line for line in table.splitlines() if 'Measuring-mat render' in line)
        self.assertIn('mat_preview.webp', row)
        self.assertIn('mat.png', row)
