"""Validate the staged TI logo composition and provenance guards."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw
from kicad_agents import display_render_sn74ahct245_ti_logo as adapter


class TICompositionTest(unittest.TestCase):
    def base(self, marking, text, bounds, folder):
        upright = Image.new('L', (512, 512), 0)
        ImageDraw.Draw(upright).rectangle((210, 200, 300, 220), fill=255)
        upright.transpose(Image.Transpose.ROTATE_270).save(Path(folder) / 'marking.png')
        return {}

    def test_logo_is_below_the_code(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(adapter, 'original_textures', self.base):
            adapter.create_textures({'rotation_degrees': 270}, 'HB245', [7.8, 7.2, 2], folder)
            image = Image.open(Path(folder) / 'marking.png').convert('L').transpose(Image.Transpose.ROTATE_90)
            self.assertGreater(sum(1 for value in image.crop((190, 220, 230, 260)).getdata() if value), 20)

    def test_rejects_wrong_code_and_changed_logo(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                adapter.create_textures({'rotation_degrees': 270}, 'HB246', [7.8, 7.2, 2], folder)
            with patch.object(adapter.renderer, 'digest', return_value='changed'):
                with self.assertRaises(ValueError):
                    adapter.create_textures({'rotation_degrees': 270}, 'HB245', [7.8, 7.2, 2], folder)


if __name__ == '__main__':
    unittest.main()
