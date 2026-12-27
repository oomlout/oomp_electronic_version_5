import unittest

import numpy as np

from kicad_agents.display_render_txb0104_stripe import replace_index


class StripeTest(unittest.TestCase):
    def test_replaces_dot_at_same_end_without_mutating_source(self):
        dot = {'vertices': [(-1, 3.5, 1.75)], 'triangles': [], 'normals': []}
        source = {'pin_indicator': dot, 'coating': object()}
        result = replace_index(source, np.array([-3, -4.35, 0]), np.array([3, 4.35, 1.75]))
        self.assertIs(source['pin_indicator'], dot)
        self.assertEqual(len(result['pin_indicator']['triangles']), 8)
        vertices = np.asarray(result['pin_indicator']['vertices'])
        self.assertTrue(np.all(vertices[:, 1] > 0))
        self.assertTrue(np.all(np.abs(vertices[:, 0]) < 1.95))
        self.assertTrue(np.allclose(vertices[:, 2], 1.7505))

    def test_rejects_unexpected_pin_one_end(self):
        with self.assertRaises(ValueError):
            replace_index({'pin_indicator': {'vertices': [(0, -3, 1)]}},
                          np.array([-3, -4.35, 0]), np.array([3, 4.35, 1.75]))


if __name__ == '__main__':
    unittest.main()
