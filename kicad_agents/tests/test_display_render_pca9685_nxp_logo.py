import tempfile
import unittest
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw
from kicad_agents import display_render_pca9685_nxp_logo as adapter


def fake_textures(marking, text, bounds, folder):
    # Rotate the fixture to the same coordinate system as the real texture.
    image = Image.new('L', (1024, 1024), 0)
    ImageDraw.Draw(image).rectangle((400, 400, 650, 440), fill=255)
    image.transpose(Image.Transpose.ROTATE_270).save(Path(folder) / 'marking.png')
    return {'fixture': True}


class PCA9685LogoTest(unittest.TestCase):
    def test_real_recipe_composition_fits_the_texture(self):
        recipes = json.loads(adapter.renderer.RECIPES.read_text(encoding='utf8'))
        marking = recipes[adapter.PART]['marking']
        with tempfile.TemporaryDirectory() as tmp:
            adapter.create_textures(marking, 'PCA9685PW', [6.4, 9.7, 1.1], Path(tmp))
            with Image.open(Path(tmp) / 'marking.png') as image:
                upright = image.transpose(Image.Transpose.ROTATE_90)
                box = upright.getbbox()
                self.assertIsNotNone(box)
                self.assertGreater(box[0], 0)
                self.assertLess(box[2], upright.width)
                self.assertLessEqual(abs(box[0] - (upright.width - box[2])), 1)

    def test_logo_is_added_left_of_upright_code(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(adapter, 'original_textures', fake_textures):
            result = adapter.create_textures({'rotation_degrees': 270}, 'PCA9685PW', [6.4, 9.7, 1.1], tmp)
            with Image.open(Path(tmp) / 'marking.png') as im:
                upright = im.transpose(Image.Transpose.ROTATE_90)
                self.assertGreater(upright.crop((0, 380, 399, 460)).getbbox()[2], 0)
                self.assertEqual(upright.getpixel((500, 420)), 255)
            self.assertEqual(result, {'fixture': True})

    def test_rejects_other_marking_and_geometry(self):
        for text, bounds in [('PCA9685', [6.4, 9.7, 1.1]), ('PCA9685PW', [3, 3, 1])]:
            with self.subTest(text=text), tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(ValueError):
                    adapter.create_textures({'rotation_degrees': 270}, text, bounds, tmp)


if __name__ == '__main__':
    unittest.main()
