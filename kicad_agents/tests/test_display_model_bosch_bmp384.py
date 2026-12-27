import unittest
import numpy as np

from kicad_agents.display_model_bosch_bmp384 import build


class TestBMP384DisplayGeometry(unittest.TestCase):
    def test_envelope_central_port_and_hollow_index(self):
        groups, lower, upper, _ = build()
        self.assertTrue(np.allclose(upper - lower, (2., 2., .956)))
        self.assertEqual(set(groups), {'coating', 'ceramic', 'termination', 'pin_indicator'})
        cap = np.asarray(groups['coating']['vertices'])
        radius = np.hypot(cap[:, 0], cap[:, 1])
        self.assertGreaterEqual(np.count_nonzero((abs(radius - .5) < .002) & (abs(cap[:, 2] - .95) < .002)), 8)
        index = np.asarray(groups['pin_indicator']['vertices'])
        self.assertTrue(np.any((index[:, 0] > .5) & (index[:, 1] > .5) & (index[:, 2] > .95)))
        pads = np.asarray(groups['termination']['vertices'])
        self.assertTrue(np.any(np.isclose(pads[:, 0], .9)))
        self.assertTrue(np.any(np.isclose(pads[:, 1], .9)))
        self.assertTrue(all(group['triangles'] for group in groups.values()))


if __name__ == '__main__':
    unittest.main()
