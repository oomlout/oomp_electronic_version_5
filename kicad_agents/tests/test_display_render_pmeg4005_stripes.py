import unittest

import numpy as np

from kicad_agents.display_render_pmeg4005_stripes import striped
from kicad_agents.specialized_render_dispatch import _pmeg4005_args


class StripeTests(unittest.TestCase):
    def setUp(self):
        triangle = {'vertices': [(-.7, -.5, .73), (-.5, -.5, .73), (-.5, .5, .73)],
                    'normals': [(0, 0, 1)] * 3, 'triangles': [(0, 1, 2)]}
        self.groups = {'coating': triangle, 'termination': triangle, 'pin_indicator': triangle}
        self.lower = np.array([-1.25, -.625, 0])
        self.upper = np.array([1.25, .625, .73])

    def test_lines_remain_at_cathode_and_body_fills_original_inset(self):
        result = striped(self.groups, self.lower, self.upper)
        lines = result['pin_indicator']
        self.assertEqual(len(lines['triangles']), 10)
        self.assertEqual(len(result['coating']['triangles']), 2)
        self.assertTrue(all(-.8 < p[0] < -.4 and p[2] > .73 for p in lines['vertices']))
        self.assertEqual(len(self.groups['coating']['triangles']), 1)

    def test_unexpected_geometry_fails_closed(self):
        with self.assertRaises(ValueError):
            striped(self.groups, self.lower, self.upper * 2)
        with self.assertRaises(ValueError):
            striped({'coating': self.groups['coating']}, self.lower, self.upper)

    def test_dispatch_only_allows_this_exact_part(self):
        part = 'electronic_diode_schottky_sod_323f_nexperia_pmeg4005ej_115'
        self.assertEqual(_pmeg4005_args(part, 'stage'), ['--output', 'stage'])
        with self.assertRaises(ValueError):
            _pmeg4005_args('unreviewed', 'stage')


if __name__ == '__main__':
    unittest.main()
