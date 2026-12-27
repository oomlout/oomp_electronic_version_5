import unittest
import numpy as np
from kicad_agents.display_render_mbr0520_microdot import add_microdot


def group(vertices):
    return {'vertices': vertices, 'normals': [(0, 0, 1)] * len(vertices), 'triangles': [(0, 1, 2)]}


class Mbr0520MicrodotTests(unittest.TestCase):
    def test_band_is_preserved_and_one_dot_added_above_body(self):
        groups = {'coating': group([(-1, -0.5, 1.25), (1, -0.5, 1.25), (0, .5, 1.25)]),
                  'termination': group([(0, 0, 0), (0, 0, .1), (0, .1, 0)]),
                  'pin_indicator': group([(-1.1, -.5, 1.26), (-.7, -.5, 1.26), (-.7, .5, 1.26)])}
        result = add_microdot(groups, np.array([-1.9, -.8, 0]), np.array([1.9, .8, 1.26]))
        self.assertEqual(result['pin_indicator']['vertices'][:3], groups['pin_indicator']['vertices'])
        self.assertEqual(len(result['pin_indicator']['triangles']), 25)
        dot = np.asarray(result['pin_indicator']['vertices'][3:])
        self.assertTrue((dot[:, 0] > 0).all())
        self.assertTrue((dot[:, 1] > 0).all())
        self.assertTrue((dot[:, 2] > 1.25).all())
        self.assertEqual(len(groups['pin_indicator']['vertices']), 3)

    def test_rejects_unexpected_band_orientation(self):
        g = group([(1, 0, 1), (1, .1, 1), (1, -.1, 1)])
        with self.assertRaisesRegex(ValueError, 'orientation'):
            add_microdot({'coating': g, 'termination': g, 'pin_indicator': g},
                         np.array([-1.9, -.8, 0]), np.array([1.9, .8, 1.26]))


if __name__ == '__main__': unittest.main()
