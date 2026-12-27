import unittest
import numpy as np

from kicad_agents.display_model_bosch_bmp581 import build


class TestBMP581DisplayGeometry(unittest.TestCase):
    def test_dimensions_ports_pad_positions_and_index(self):
        groups, lower, upper, _ = build()
        self.assertTrue(np.allclose(upper - lower, (2., 2., .756)))
        self.assertEqual(set(groups), {'coating', 'ceramic', 'termination', 'pin_indicator'})
        pads = np.asarray(groups['termination']['vertices'])
        self.assertTrue(np.any(np.isclose(pads[:, 0], -.9)))
        self.assertTrue(np.any(np.isclose(pads[:, 0], .9)))
        self.assertTrue(np.any(np.isclose(pads[:, 1], -.9)))
        self.assertTrue(np.any(np.isclose(pads[:, 1], .9)))
        cap = np.asarray(groups['coating']['vertices'])
        for x, y in ((.335, .335), (.455, .455)):
            radius = np.hypot(cap[:, 0] - x, cap[:, 1] - y)
            self.assertGreaterEqual(np.count_nonzero((abs(radius - .015) < .002) & (abs(cap[:, 2] - .75) < .002)), 5)
        marker = np.asarray(groups['pin_indicator']['vertices'])
        self.assertLess(marker[:, 0].min(), -.3)
        self.assertGreater(marker[:, 0].max(), .45)
        self.assertTrue(all(group['triangles'] for group in groups.values()))


if __name__ == '__main__':
    unittest.main()
