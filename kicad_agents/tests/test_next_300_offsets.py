"""Check physical-to-mask coordinates without creating an image."""
import unittest

from helper.render.studio.textures import marking_origin


class MarkingOffsetTest(unittest.TestCase):
    def position(self, **marking):
        return marking_origin(marking, (8, 4), (800, 200), (100, 50))

    def test_center_and_x_only_unchanged(self):
        self.assertEqual(self.position(), (350, 75))
        self.assertEqual(self.position(offset_x_mm=-1), (250, 75))

    def test_offset_in_package_axes_after_rotation(self):
        self.assertEqual(self.position(rotation_degrees=270, offset_x_mm=1, offset_y_mm=.5), (450, 50))
        self.assertEqual(self.position(offset_y_mm=-1.5), (350, 150))

    def test_reject_invalid_offsets(self):
        for v in (True, float("nan"), float("inf"), "1", -1.75, 1.75):
            with self.subTest(v=v), self.assertRaises(ValueError):
                self.position(offset_y_mm=v)
