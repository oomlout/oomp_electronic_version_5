import unittest

import numpy as np

from kicad_agents.display_model_diodes_x2_dfn2015_3 import build


class DiodesX2DfnTest(unittest.TestCase):
    def test_envelope_and_index_location(self):
        groups, lower, upper, _ = build()
        np.testing.assert_allclose(upper - lower, [2.0, 1.5, .4])
        self.assertEqual(set(groups), {'coating', 'termination', 'pin_indicator'})
        for mesh in groups.values():
            vertices = np.asarray(mesh['vertices'])
            self.assertTrue(np.isfinite(vertices).all())
            self.assertTrue((vertices >= lower - 1e-7).all())
            self.assertTrue((vertices <= upper + 1e-7).all())
        index = np.asarray(groups['pin_indicator']['vertices']).mean(axis=0)
        self.assertLess(index[0], 0)
        self.assertGreater(index[1], 0)

    def test_two_small_terminals_and_opposite_drain(self):
        groups, _, _, _ = build()
        vertices = np.asarray(groups['termination']['vertices'])
        small_side = vertices[vertices[:, 0] < -.6]
        drain_side = vertices[vertices[:, 0] > 0]
        self.assertGreater(len(small_side), 0)
        self.assertGreater(len(drain_side), 0)
        self.assertTrue((np.abs(small_side[:, 1]) > .3).all())
        self.assertTrue((vertices[:, 2] <= .02 + 1e-7).all())

    def test_index_does_not_overlap_body_top(self):
        groups, _, _, _ = build()
        point = np.array([-.72, .55])

        def covers_point(mesh):
            vertices = np.asarray(mesh['vertices'])
            for indices in mesh['triangles']:
                triangle = vertices[list(indices)]
                if not np.allclose(triangle[:, 2], .4, atol=1e-7):
                    continue
                a, b, c = triangle[:, :2] - point
                cross = lambda u, v: u[0] * v[1] - u[1] * v[0]
                signs = [cross(a, b), cross(b, c), cross(c, a)]
                if (all(s >= -1e-10 for s in signs) or
                        all(s <= 1e-10 for s in signs)):
                    return True
            return False

        self.assertFalse(covers_point(groups['coating']))
        self.assertTrue(covers_point(groups['pin_indicator']))


if __name__ == '__main__':
    unittest.main()
