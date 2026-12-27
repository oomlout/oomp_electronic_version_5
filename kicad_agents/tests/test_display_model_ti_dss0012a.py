"""Geometry checks for the display-only TI DSS0012A WSON model."""
import unittest

import numpy as np

from kicad_agents.display_model_ti_dss0012a import build


class Dss0012aGeometryTest(unittest.TestCase):
    def test_nominal_bounds_pin_index_and_terminal_pitch(self):
        groups, lower, upper, _ = build()
        self.assertEqual(set(groups), {'coating', 'termination', 'pin_indicator'})
        vertices = np.array([p for group in groups.values() for p in group['vertices']])
        np.testing.assert_allclose(vertices.min(axis=0), lower, atol=1e-6)
        np.testing.assert_allclose(vertices.max(axis=0), upper, atol=1e-6)
        np.testing.assert_allclose(upper - lower, [2, 3, .8], atol=1e-6)
        pins = np.array(groups['termination']['vertices'])
        pin_edges = sorted(set(round(float(y), 3) for x, y, _ in pins if abs(x) > .6))
        self.assertEqual(pin_edges, [-1.375, -1.125, -.875, -.625, -.375, -.125,
                                     .125, .375, .625, .875, 1.125, 1.375])
        dot = np.array(groups['pin_indicator']['vertices']).mean(axis=0)
        self.assertLess(dot[0], 0)
        self.assertGreater(dot[1], 0)


if __name__ == '__main__':
    unittest.main()
