"""Test the documented AON7401 logo and its evidence guard."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw
from kicad_agents import display_render_aon7401_logo as adapter


class AOSLogoTest(unittest.TestCase):
    def base(self, marking, text, bounds, folder):
        image = Image.new('L', (512, 512), 0)
        ImageDraw.Draw(image).rectangle((210, 200, 300, 220), fill=255)
        image.save(Path(folder) / 'marking.png')
        return {}

    def test_logo_above_and_left_of_code(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(adapter, 'original_textures', self.base):
            adapter.create_textures({'rotation_degrees': 0}, '7401', [3.2, 3.2, .801], folder)
            image = Image.open(Path(folder) / 'marking.png').convert('L')
            self.assertGreater(sum(value > 0 for value in image.crop((175, 170, 215, 200)).getdata()), 20)

    def test_rejects_wrong_code_or_changed_logo(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                adapter.create_textures({'rotation_degrees': 0}, '7402', [3.2, 3.2, .801], folder)
            with patch.object(adapter.renderer, 'digest', return_value='changed'):
                with self.assertRaises(ValueError):
                    adapter.create_textures({'rotation_degrees': 0}, '7401', [3.2, 3.2, .801], folder)


if __name__ == '__main__':
    unittest.main()
