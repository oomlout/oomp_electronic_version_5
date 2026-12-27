import unittest

import numpy as np

from kicad_agents.display_render_lm66200_stripe import add_stripe


class LM66200StripeTest(unittest.TestCase):
    def test_preserves_dot_and_adds_stripe_at_same_end(self):
        dot = {'vertices': [(-.36, .81, .625)], 'normals': [(0, 0, 1)], 'triangles': []}
        source = {'pin_indicator': dot, 'coating': {'vertices': [(0, 0, .625)]}}
        result = add_stripe(source, np.array([-.8, -1.05, 0]), np.array([.8, 1.05, .695]))
        self.assertEqual(len(dot['vertices']), 1)
        self.assertEqual(result['pin_indicator']['vertices'][0], dot['vertices'][0])
        stripe = np.asarray(result['pin_indicator']['vertices'][1:])
        self.assertTrue(np.all(stripe[:, 1] > 0))
        self.assertTrue(np.allclose(stripe[:, 2], .6255))
        self.assertEqual(len(result['pin_indicator']['triangles']), 2)

    def test_rejects_wrong_index_end(self):
        groups = {'pin_indicator': {'vertices': [(0, -.8, .6)]},
                  'coating': {'vertices': [(0, 0, .6)]}}
        with self.assertRaises(ValueError):
            add_stripe(groups, np.array([-.8, -1.05, 0]), np.array([.8, 1.05, .695]))


if __name__ == '__main__':
    unittest.main()
