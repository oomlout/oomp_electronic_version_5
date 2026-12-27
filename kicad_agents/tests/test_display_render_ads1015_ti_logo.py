import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image, ImageDraw

from kicad_agents import display_render_ads1015_ti_logo as adapter
from kicad_agents.specialized_render_dispatch import _ads1015_logo_args


class ADS1015LogoTests(unittest.TestCase):
    def test_dispatch_is_restricted_to_reviewed_part(self):
        self.assertEqual(_ads1015_logo_args(adapter.PART, 'stage'), [adapter.PART, '--output', 'stage'])
        with self.assertRaises(ValueError):
            _ads1015_logo_args('unreviewed', 'stage')

    def test_recipe_pins_source_and_exact_order_photo(self):
        root = Path(__file__).resolve().parents[2]
        recipe = json.loads((root / 'source_file/display_render/recipes.json').read_bytes())[adapter.PART]
        requirement = recipe['model']['required_adapter']
        self.assertEqual(requirement['module'], 'display_render_ads1015_ti_logo')
        self.assertEqual(requirement['sha256'], hashlib.sha256(Path(adapter.__file__).read_bytes()).hexdigest())
        evidence = recipe['marking']['evidence']
        self.assertEqual(evidence['sample_photo_sha256'], hashlib.sha256((root / evidence['sample_photo_file']).read_bytes()).hexdigest())

    def test_logo_is_added_and_wrong_code_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            def base(marking, text, bounds, folder):
                image = Image.new('L', (512, 512))
                ImageDraw.Draw(image).rectangle((190, 200, 310, 280), fill=255)
                image.save(Path(folder) / 'marking.png')
                return 'base'
            with patch.object(adapter, 'original_textures', base):
                self.assertEqual(adapter.create_textures({'rotation_degrees': 270}, 'BRPI', None, directory), 'base')
                image = Image.open(Path(directory) / 'marking.png').convert('L')
                self.assertGreater(sum(value != 0 for value in image.getdata()), 121 * 81)
                with self.assertRaises(ValueError):
                    adapter.create_textures({'rotation_degrees': 270}, 'WRONG', None, directory)
                with self.assertRaises(ValueError):
                    adapter.create_textures({'rotation_degrees': 0}, 'BRPI', None, directory)


if __name__ == '__main__':
    unittest.main()
