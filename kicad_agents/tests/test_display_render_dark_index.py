"""Material adaptation must not change other package or scene materials."""
import copy
import unittest

from kicad_agents.display_render_dark_index import DARK_INDEX, darken_scene


class DarkIndexTests(unittest.TestCase):
    def test_changes_only_index_and_preserves_original(self):
        scene = {'type': 'scene', 'coating': {'type': 'obj', 'bsdf': {'type': 'diffuse'}},
                 'pin_indicator': {'type': 'obj', 'bsdf': {'type': 'bumpmap',
                     'texture': {'type': 'bitmap'}, 'material': {'type': 'old'}}}}
        before = copy.deepcopy(scene)
        result = darken_scene(scene)
        self.assertEqual(scene, before)
        self.assertEqual(result['coating'], before['coating'])
        self.assertEqual(result['pin_indicator']['bsdf']['material'], DARK_INDEX)
        self.assertEqual(result['pin_indicator']['bsdf']['texture'], {'type': 'bitmap'})

    def test_requires_indicator_mesh(self):
        with self.assertRaises(ValueError):
            darken_scene({'type': 'scene'})


if __name__ == '__main__':
    unittest.main()
