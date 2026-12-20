import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("three_d/dc_022b")
        result = helper.run(**read(helper.examples[0]))
        for actual, expected in zip(result["bounds_mm"], [17.8, 22 / 3**0.5, 11]):
            self.assertAlmostEqual(actual, expected, delta=0.025)
        self.assertTrue(all(result["triangles"].values()))
