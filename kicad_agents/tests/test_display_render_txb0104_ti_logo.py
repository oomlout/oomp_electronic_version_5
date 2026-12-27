"""Test TXB0104D sample-based markings and the recess cap."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
from PIL import Image, ImageDraw
from kicad_agents import display_render_txb0104_ti_logo as adapter


class TXBTest(unittest.TestCase):
    def base(self, marking, text, bounds, folder):
        upright = Image.new('L', (512, 512), 0)
        ImageDraw.Draw(upright).rectangle((210, 200, 300, 220), fill=255)
        upright.transpose(Image.Transpose.ROTATE_270).save(Path(folder) / 'marking.png')
        return {}

    def test_logo_above_code(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(adapter, 'original_textures', self.base):
            adapter.create_textures({'rotation_degrees': 270}, 'TXB0104', [6, 8.7, 1.75], folder)
            image = Image.open(Path(folder) / 'marking.png').convert('L').transpose(Image.Transpose.ROTATE_90)
            self.assertGreater(sum(value > 0 for value in image.crop((200, 160, 240, 200)).getdata()), 20)

    def test_rejects_bad_code_and_logo_hash(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                adapter.create_textures({'rotation_degrees': 270}, 'TXB0108', [6, 8.7, 1.75], folder)
            with patch.object(adapter.renderer, 'digest', return_value='changed'):
                with self.assertRaises(ValueError):
                    adapter.create_textures({'rotation_degrees': 270}, 'TXB0104', [6, 8.7, 1.75], folder)

    def test_indicator_surface_becomes_body_cap(self):
        face = {'vertices': [(0, 3.5, 1.75), (1, 3.5, 1.75), (0, 3.6, 1.75)],
                'normals': [(0, 0, 1)] * 3, 'triangles': [(0, 1, 2)]}
        groups = {'coating': {k: list(v) for k, v in face.items()}, 'pin_indicator': face}
        with patch.object(adapter, 'load_coloured_step', return_value=(groups, np.array([-3, -4.35, 0]), np.array([3, 4.35, 1.75]), {})):
            result, _, _, _ = adapter.load('unused', {})
        self.assertEqual(len(result['coating']['triangles']), 2)
        self.assertEqual(tuple(result['coating']['triangles'][1]), (3, 4, 5))
        self.assertEqual(len(result['pin_indicator']['triangles']), 8)


if __name__ == '__main__':
    unittest.main()
