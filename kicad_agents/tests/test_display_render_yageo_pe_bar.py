import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from PIL import Image
from kicad_agents import display_render_yageo_pe_bar as adapter
from kicad_agents import mat_package
from kicad_agents import specialized_render_dispatch as dispatch


class YageoPEBarTests(unittest.TestCase):
    def test_dispatch_only_allows_reviewed_order(self):
        build = dispatch.REGISTRY['display_render_yageo_pe_bar']
        for part in ('electronic_resistor_0603_0_05_ohm', 'electronic_resistor_2512_0_05_ohm'):
            self.assertEqual(build(part, Path('staging')), [part, '--output', 'staging'])
        with self.assertRaises(ValueError):
            build('electronic_resistor_1206_0_05_ohm', Path('staging'))

    def test_overbar_is_above_both_values(self):
        marking = {'font_file': 'arialbd.ttf', 'maximum_width_mm': .76, 'maximum_height_mm': .32}
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for text in adapter.PARTS.values():
                adapter.original_textures(marking, text, [1.6, .8, .45], folder)
                before = Image.open(folder / 'marking.png').getbbox()
                adapter.create_textures(marking, text, [1.6, .8, .45], folder)
                after = Image.open(folder / 'marking.png').getbbox()
                self.assertLess(after[1], before[1])

    def test_wrong_code_fails_closed(self):
        with self.assertRaises(ValueError):
            adapter.create_textures({}, '51', [1.6, .8, .45], Path('.'))

    def test_mat_worker_uses_pinned_hook(self):
        original = lambda *args: None
        worker = SimpleNamespace(create_textures=original)
        manifest = {'model': {'adapter_sha256': adapter.renderer.digest(adapter.__file__)},
                    'recipe': {'model': {'relative_path': 'example.step'}}}
        mat_package.apply_package_adapter(Path(next(iter(adapter.PARTS))), manifest, worker, Path('.'))
        self.assertIs(worker.create_textures.__globals__['original_textures'], original)


if __name__ == '__main__':
    unittest.main()
