import unittest
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from kicad_agents.required_render_adapter import adapter_provenance_valid, required_adapter


class RequiredAdapterTest(unittest.TestCase):
    def setUp(self):
        self.digest = 'a' * 64
        self.recipe = {'model': {'required_adapter': {
            'module': 'display_render_example', 'sha256': self.digest}}}
        self.manifest = {'model': {'adapter_sha256': self.digest}}

    def test_matching_source_and_manifest(self):
        self.assertTrue(adapter_provenance_valid(
            self.recipe, self.manifest,
            lambda digest, path: digest == self.digest and path == 'kicad_agents/display_render_example.py'))

    def test_generic_or_wrong_adapter_cannot_pass(self):
        self.assertFalse(adapter_provenance_valid(self.recipe, {'model': {}}, lambda *_: True))
        self.assertFalse(adapter_provenance_valid(self.recipe, {'model': {'adapter_sha256': 'b' * 64}}, lambda *_: True))
        self.assertFalse(adapter_provenance_valid(self.recipe, self.manifest, lambda *_: False))

    def test_malformed_requirement_fails_closed(self):
        for item in ({}, {'module': '../example', 'sha256': self.digest},
                     {'module': 'display_render_example', 'sha256': 'bad'}):
            recipe = {'model': {'required_adapter': item}}
            with self.assertRaises(ValueError):
                required_adapter(recipe)
            self.assertFalse(adapter_provenance_valid(recipe, self.manifest, lambda *_: True))

    def test_ordinary_recipes_remain_compatible(self):
        self.assertTrue(adapter_provenance_valid({'model': {}}, {}, lambda *_: False))

    def test_intake_refuses_to_run_generic_renderer(self):
        from kicad_agents import intake_render
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            recipe_file = root / 'source_file/display_render/recipes.json'
            recipe_file.parent.mkdir(parents=True)
            recipe_file.write_text(json.dumps({'electronic_example': self.recipe}), encoding='utf-8')
            with patch.object(intake_render, 'ROOT', root), patch.object(intake_render.subprocess, 'run') as run:
                with self.assertRaisesRegex(ValueError, 'not been registered'):
                    intake_render.run({}, {}, root / 'parts/electronic_example')
                run.assert_not_called()

    def test_intake_uses_specialist_then_checks_published_provenance(self):
        from kicad_agents import intake_render, specialized_render_dispatch
        import working_oomp_populate_display_render
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            recipe_file = root / 'source_file/display_render/recipes.json'
            recipe_file.parent.mkdir(parents=True)
            recipe_file.write_text(json.dumps({'electronic_example': self.recipe}), encoding='utf-8')
            part = {}
            def apply(parts):
                parts['electronic_example']['display_render'] = {'verified': True}
            with patch.object(intake_render, 'ROOT', root), \
                 patch.object(specialized_render_dispatch, 'dispatch') as dispatch, \
                 patch.object(working_oomp_populate_display_render, 'apply_extras', side_effect=apply):
                result = intake_render.run(part, {}, root / 'parts/electronic_example')
            self.assertEqual(result['status'], 'detailed')
            self.assertEqual(dispatch.call_args.args[:3],
                             ('electronic_example', self.recipe, root / 'parts/electronic_example/data/display_render'))

    def test_intake_rejects_specialist_without_published_provenance(self):
        from kicad_agents import intake_render, specialized_render_dispatch
        import working_oomp_populate_display_render
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            recipe_file = root / 'source_file/display_render/recipes.json'
            recipe_file.parent.mkdir(parents=True)
            recipe_file.write_text(json.dumps({'electronic_example': self.recipe}), encoding='utf-8')
            with patch.object(intake_render, 'ROOT', root), \
                 patch.object(specialized_render_dispatch, 'dispatch'), \
                 patch.object(working_oomp_populate_display_render, 'apply_extras'):
                with self.assertRaisesRegex(ValueError, 'provenance'):
                    intake_render.run({}, {}, root / 'parts/electronic_example')

    def test_derived_recipe_also_cannot_use_generic_renderer(self):
        from kicad_agents import intake_render
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with patch.object(intake_render, 'ROOT', root), \
                 patch.object(intake_render, 'intake_recipe', return_value=self.recipe), \
                 patch.object(intake_render.subprocess, 'run') as run:
                with self.assertRaisesRegex(ValueError, 'derived recipe requires a package adapter'):
                    intake_render.run({}, {}, root / 'parts/electronic_example')
                run.assert_not_called()


if __name__ == '__main__':
    unittest.main()
