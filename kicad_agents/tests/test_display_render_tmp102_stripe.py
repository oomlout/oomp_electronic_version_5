import unittest

import numpy as np

from kicad_agents.display_render_tmp102_stripe import replace_index
from kicad_agents.specialized_render_dispatch import _tmp102_args


class TMP102StripeTests(unittest.TestCase):
    def setUp(self):
        body = {'vertices': [(0, 0, .63), (.1, 0, .63), (0, .1, .63)],
                'normals': [(0, 0, 1)] * 3, 'triangles': [(0, 1, 2)]}
        dot = {'vertices': [(-.2, .3, .63), (-.1, .3, .63), (-.2, .4, .63)],
               'normals': [(0, 0, 1)] * 3, 'triangles': [(0, 1, 2)]}
        self.groups = {'coating': body, 'termination': body, 'pin_indicator': dot}
        self.lower = np.array([-.8, -.8, 0])
        self.upper = np.array([.8, .8, .63])

    def test_stripe_at_pin_one_end_and_original_inset_filled(self):
        result = replace_index(self.groups, self.lower, self.upper)
        self.assertEqual(len(result['coating']['triangles']), 2)
        self.assertTrue(all(.6 < p[1] < .7 and p[2] > .63
                            for p in result['pin_indicator']['vertices']))
        self.assertEqual(len(self.groups['coating']['triangles']), 1)

    def test_rejects_wrong_package_and_wrong_index(self):
        with self.assertRaises(ValueError):
            replace_index(self.groups, self.lower, self.upper * 2)
        self.groups['pin_indicator']['vertices'] = [(0, -.4, .63)] * 3
        with self.assertRaises(ValueError):
            replace_index(self.groups, self.lower, self.upper)

    def test_dispatch_is_limited_to_exact_order(self):
        part = 'electronic_ic_sensor_temperature_sot_563_texas_instruments_tmp102aidrlr'
        self.assertEqual(_tmp102_args(part, 'stage'), ['--output', 'stage'])
        with self.assertRaises(ValueError):
            _tmp102_args('unreviewed_part', 'stage')


if __name__ == '__main__':
    unittest.main()
