"""Check the LM66200 pin-one dot is flat and source changes are rejected."""
import unittest
from unittest.mock import patch
import numpy as np
from kicad_agents import display_render_lm66200_flat_index as adapter


class FlatIndexTest(unittest.TestCase):
    def groups(self):
        body = {'vertices': [(-.6, -1, 0), (.6, 1, .625)], 'normals': [(0, 0, 1)] * 2, 'triangles': []}
        dot = {'vertices': [(-.415, .765, .625), (-.315, .865, .695)], 'normals': [(0, 0, 1)] * 2, 'triangles': []}
        return {'coating': body, 'pin_indicator': dot}

    def test_dot_and_stripe_share_body_surface(self):
        with patch.object(adapter, 'load_coloured_step', return_value=(self.groups(), np.array([-.8, -1.05, 0]), np.array([.8, 1.05, .695]), {})):
            groups, _, upper, _ = adapter.load('unused', {})
        points = np.array(groups['pin_indicator']['vertices'])
        self.assertTrue(np.allclose(points[:, 2], .6255))
        self.assertAlmostEqual(upper[2], .6255)
        self.assertEqual(len(groups['pin_indicator']['triangles']), 34)

    def test_reject_changed_stripe_source(self):
        with patch.object(adapter.renderer, 'digest', return_value='changed'):
            with self.assertRaises(ValueError):
                adapter.load('unused', {})


if __name__ == '__main__':
    unittest.main()
