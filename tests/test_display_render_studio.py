import unittest

from kicad_agents.display_render_studio import studio_for_recipe


class StudioCameraTests(unittest.TestCase):
    def setUp(self):
        self.studio = {'camera_direction': [1.3, -2.4, 2.4], 'exposure': 1.25,
                       'lights': [{'name': 'key'}]}

    def test_default_preserves_existing_studio(self):
        self.assertEqual(studio_for_recipe(self.studio, {}), self.studio)

    def test_override_only_changes_direction_without_mutating_default(self):
        recipe = {'camera_direction': [1.0, -3.0, 1.3]}
        result = studio_for_recipe(self.studio, recipe)
        self.assertEqual(result['camera_direction'], recipe['camera_direction'])
        self.assertEqual(result['exposure'], self.studio['exposure'])
        self.assertEqual(result['lights'], self.studio['lights'])
        self.assertEqual(self.studio['camera_direction'], [1.3, -2.4, 2.4])

    def test_rejects_nonfinite_degenerate_or_invalid_vectors(self):
        for direction in ([0, 0, 0], [0, 0, 2], [1, 2], [True, 0, 1],
                          [float('nan'), 1, 1], [float('inf'), 1, 1], 'front'):
            with self.subTest(direction=direction):
                self.assertIsNone(studio_for_recipe(self.studio, {'camera_direction': direction}))


if __name__ == '__main__':
    unittest.main()
