import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("render/studio")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result, {"exposure": 1.25, "camera_direction": [1.3, -2.4, 2.4]}
        )
        self.assertIsNone(helper.run(studio={}, recipe={"camera_direction": [0, 0, 1]}))
