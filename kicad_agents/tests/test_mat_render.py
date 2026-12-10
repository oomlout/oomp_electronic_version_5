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
            manifest = {'inputs': mat.inputs(folder),
                        'artifacts': {name: mat.digest(folder / name) for name in mat.OUTPUTS}}
            (folder / 'mat_manifest.json').write_text(json.dumps(manifest))
            self.assertTrue(mat.current(folder))
            with patch.object(mat, 'inputs', return_value={}):
                self.assertFalse(mat.current(folder))
            (folder / 'mat_preview.webp').unlink()
            self.assertFalse(mat.current(folder))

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
