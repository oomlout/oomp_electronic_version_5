import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw
from kicad_agents import display_render_bosch_bno055_marking as adapter


def fake_textures(marking, text, bounds, folder):
    mask = Image.new('L', (1024, 512), 0)
    ImageDraw.Draw(mask).rectangle((700, 220, 820, 270), fill=255)
    mask.save(Path(folder) / 'marking.png')
    return {'fixture': True}


class BNO055MarkingTest(unittest.TestCase):
    def test_moves_fixed_code_to_the_pin_one_line(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(adapter, 'original_textures', fake_textures):
            result = adapter.create_textures({'offset_x_mm': 1.25, 'rotation_degrees': 0},
                                             '701', [5.2, 3.8, 1.025], tmp)
            self.assertEqual(result, {'fixture': True})
            with Image.open(Path(tmp) / 'marking.png') as image:
                self.assertEqual(image.getbbox(), (700, 118, 821, 169))

    def test_rejects_wrong_identity_and_geometry(self):
        for text, bounds in [('702', [5.2, 3.8, 1.025]), ('701', [3, 3, 1])]:
            with self.subTest(text=text, bounds=bounds), tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(ValueError):
                    adapter.create_textures({'offset_x_mm': 1.25, 'rotation_degrees': 0}, text, bounds, tmp)


if __name__ == '__main__':
    unittest.main()
