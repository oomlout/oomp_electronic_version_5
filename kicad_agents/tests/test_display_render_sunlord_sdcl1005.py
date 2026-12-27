import unittest
import numpy as np
from kicad_agents.display_render_sunlord_sdcl1005 import add_patches


class SunlordPatchesTest(unittest.TestCase):
    def test_two_separate_surface_patches(self):
        groups = {'ceramic': {'vertices': [(-.3, -.23, .02), (.3, .23, .48)]},
                  'termination': {}}
        out = add_patches(groups, [-.5, -.25, 0], [.5, .25, .5])
        patch = out['pin_indicator']
        vertices = np.asarray(patch['vertices'])
        self.assertEqual(len(patch['triangles']), 4)
        self.assertTrue(np.all(vertices[:, 2] > .48))
        self.assertLess(vertices[:4, 0].max(), vertices[4:, 0].min())
        self.assertLessEqual(abs(vertices[:, 0]).max(), .3)
        self.assertLessEqual(abs(vertices[:, 1]).max(), .23)
        self.assertNotIn('pin_indicator', groups)

    def test_unexpected_geometry_rejected(self):
        groups = {'ceramic': {'vertices': [(0, 0, .48)]}}
        with self.assertRaises(ValueError):
            add_patches(groups, [-.5, -.25, 0], [.5, .25, .4])


if __name__ == '__main__':
    unittest.main()
