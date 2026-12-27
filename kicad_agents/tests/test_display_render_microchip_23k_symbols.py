import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from PIL import Image
from kicad_agents import display_render_microchip_23k_symbols as adapter
from kicad_agents import mat_package
from kicad_agents import specialized_render_dispatch as dispatch


class Microchip23KSymbolsTests(unittest.TestCase):
    def test_dispatch_is_limited_to_the_reviewed_order(self):
        build = dispatch.REGISTRY['display_render_microchip_23k_symbols']
        part = 'electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn'
        self.assertEqual(build(part, Path('scratch')), [part, '--output', 'scratch'])
        part = 'electronic_ic_memory_serial_sram_64_kilobit_soic_8_microchip_23k640_i_sn'
        self.assertEqual(build(part, Path('scratch')), [part, '--output', 'scratch'])
        with self.assertRaises(ValueError):
            build('electronic_ic_memory_serial_sram_64_kilobit_soic_8_unknown', Path('scratch'))

    def test_symbols_added_to_both_fixed_part_markings(self):
        marking = {'font_file': 'arialbd.ttf', 'rotation_degrees': 270,
                   'maximum_width_mm': 2.6, 'maximum_height_mm': 1.0}
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for text in adapter.PARTS.values():
                adapter.original_textures(marking, text, [6, 4.9, 1.75], folder)
                before = Image.open(folder / 'marking.png').getbbox()
                adapter.create_textures(marking, text, [6, 4.9, 1.75], folder)
                after = Image.open(folder / 'marking.png').getbbox()
                self.assertLess(after[0], before[0])
            for name, expected in adapter.HASHES.items():
                self.assertEqual(adapter.renderer.digest(adapter.SYMBOLS / (name + '.png')), expected)

    def test_unknown_or_variable_code_rejected(self):
        with self.assertRaises(ValueError):
            adapter.create_textures({'rotation_degrees': 270}, '23K256I\nSN 0528', [6, 4.9, 1.75], Path('.'))

    def test_mat_worker_uses_pinned_hook(self):
        original = lambda *args: None
        worker = SimpleNamespace(create_textures=original)
        manifest = {'model': {'adapter_sha256': adapter.renderer.digest(adapter.__file__)},
                    'recipe': {'model': {'relative_path': 'example.step'}}}
        mat_package.apply_package_adapter(Path(next(iter(adapter.PARTS))), manifest, worker, Path('.'))
        self.assertEqual(worker.create_textures.__name__, 'create_textures')
        self.assertIs(worker.create_textures.__globals__['original_textures'], original)


if __name__ == '__main__':
    unittest.main()
