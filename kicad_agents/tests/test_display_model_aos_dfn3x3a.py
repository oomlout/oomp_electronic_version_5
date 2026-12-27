import unittest


class TestAosDfn3x3a(unittest.TestCase):
    def test_envelope_and_terminal_pitch(self):
        import numpy as np
        from kicad_agents.display_model_aos_dfn3x3a import build

        roles, low, high, _ = build()
        self.assertEqual(set(roles), {'coating', 'termination', 'pin_indicator'})
        np.testing.assert_allclose(high - low, [3.2, 3.2, .801], atol=1e-6)
        body = np.array(roles['coating']['vertices'])
        np.testing.assert_allclose(np.ptp(body, axis=0), [3., 3., .75], atol=1e-6)
        pins = np.array(roles['termination']['vertices'])
        edge = pins[pins[:, 1] < -1.59]
        xs = sorted(set(np.round(edge[:, 0], 3)))
        np.testing.assert_allclose(xs, [-1.125, -.825, -.475, -.175,
                                        .175, .475, .825, 1.125], atol=1e-5)
        self.assertGreater(pins[:, 1].max(), 1.59)
        dot = np.array(roles['pin_indicator']['vertices'])
        self.assertLess(dot[:, 0].mean(), 0)
        self.assertLess(dot[:, 1].mean(), 0)


if __name__ == '__main__':
    unittest.main()
