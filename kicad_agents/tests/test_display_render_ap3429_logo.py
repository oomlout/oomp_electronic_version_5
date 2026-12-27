import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from PIL import Image
from kicad_agents import display_render_ap3429_logo as adapter
from kicad_agents import mat_package


class AP3429LogoTests(unittest.TestCase):
    def test_logo_extends_mask_before_code_and_provenance_is_pinned(self):
        marking = {'font_file': 'arialbd.ttf', 'rotation_degrees': 270,
                   'maximum_width_mm': 1.2, 'maximum_height_mm': .4}
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            adapter.original_textures(marking, 'L2E', [2.8, 2.9, .95], folder)
            original = Image.open(folder / 'marking.png').getbbox()
            adapter.create_textures(marking, 'L2E', [2.8, 2.9, .95], folder)
            with Image.open(folder / 'marking.png') as image:
                revised = image.getbbox()
            self.assertLess(revised[1], original[1])
            self.assertEqual(adapter.renderer.digest(adapter.LOGO), adapter.LOGO_SHA256)

    def test_wrong_part_fails_closed(self):
        with self.assertRaises(ValueError):
            adapter.create_textures({'rotation_degrees': 270}, 'OTHER', [2.8, 2.9, .95], Path('.'))

    def test_mat_worker_loads_same_hash_pinned_texture_hook(self):
        original = lambda *args: None
        renderer = SimpleNamespace(create_textures=original)
        manifest = {'model': {'adapter_sha256': adapter.renderer.digest(adapter.__file__)},
                    'recipe': {'model': {'relative_path': 'example.step'}}}
        mat_package.apply_package_adapter(Path(adapter.PART), manifest, renderer, Path('.'))
        self.assertTrue(callable(renderer.create_textures))
        self.assertEqual(renderer.create_textures.__name__, 'create_textures')
        self.assertIs(renderer.create_textures.__globals__['original_textures'], original)


if __name__ == '__main__':
    unittest.main()
