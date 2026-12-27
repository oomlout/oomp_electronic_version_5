import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from PIL import Image
from kicad_agents import display_render_ft231xs_logo as adapter, mat_package


class FT231XSLogoTests(unittest.TestCase):
    def test_logo_extends_texture_and_is_hash_pinned(self):
        marking = {'font_file': 'arialbd.ttf', 'rotation_degrees': 270,
                   'maximum_width_mm': 6.0, 'maximum_height_mm': 1.2}
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            adapter.original_textures(marking, 'FT231XS', [5.99, 8.7, 1.6256], folder)
            before = Image.open(folder / 'marking.png').getbbox()
            adapter.create_textures(marking, 'FT231XS', [5.99, 8.7, 1.6256], folder)
            after = Image.open(folder / 'marking.png').getbbox()
            self.assertNotEqual(before, after)
            self.assertEqual(adapter.renderer.digest(adapter.LOGO), adapter.LOGO_SHA256)

    def test_wrong_text_rejected(self):
        with self.assertRaises(ValueError):
            adapter.create_textures({'rotation_degrees': 270}, 'OTHER', [5.99, 8.7, 1.6256], Path('.'))

    def test_mat_uses_same_adapter(self):
        original = lambda *args: None
        renderer = SimpleNamespace(create_textures=original)
        manifest = {'model': {'adapter_sha256': adapter.renderer.digest(adapter.__file__)},
                    'recipe': {'model': {'relative_path': 'example.step'}}}
        mat_package.apply_package_adapter(Path(adapter.PART), manifest, renderer, Path('.'))
        self.assertIs(renderer.create_textures.__globals__['original_textures'], original)


if __name__ == '__main__':
    unittest.main()
