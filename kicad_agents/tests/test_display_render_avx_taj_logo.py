import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from PIL import Image
from kicad_agents import display_render_avx_taj_logo as adapter, mat_package
from kicad_agents.specialized_render_dispatch import _avx_taj_logo_args


class AvxTajLogoTests(unittest.TestCase):
    def test_dispatch_is_limited_to_exact_order(self):
        output = Path('tmp') / 'output'
        self.assertEqual(_avx_taj_logo_args(adapter.PART, output), [adapter.PART, '--output', str(output)])
        with self.assertRaises(ValueError):
            _avx_taj_logo_args('another_part', output)

    def test_logo_is_pinned_and_extends_texture(self):
        marking = {'font_file': 'arialbd.ttf', 'maximum_width_mm': 1.05,
                   'maximum_height_mm': .45, 'offset_x_mm': .6}
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            adapter.original_textures(marking, '106 C', [3.2, 1.6, 1.6], folder)
            before = Image.open(folder / 'marking.png').getbbox()
            adapter.create_textures(marking, '106 C', [3.2, 1.6, 1.6], folder)
            after = Image.open(folder / 'marking.png').getbbox()
            self.assertNotEqual(before, after)
            self.assertEqual(adapter.renderer.digest(adapter.LOGO), adapter.LOGO_SHA256)

    def test_unexpected_marking_rejected(self):
        with self.assertRaises(ValueError):
            adapter.create_textures({}, 'OTHER', [3.2, 1.6, 1.6], Path('.'))

    def test_mat_uses_same_adapter(self):
        original = lambda *args: None
        renderer = SimpleNamespace(create_textures=original)
        manifest = {'model': {'adapter_sha256': adapter.renderer.digest(adapter.__file__)},
                    'recipe': {'model': {'relative_path': 'example.step'}}}
        mat_package.apply_package_adapter(Path(adapter.PART), manifest, renderer, Path('.'))
        self.assertIs(renderer.create_textures.__globals__['original_textures'], original)


if __name__ == '__main__':
    unittest.main()
