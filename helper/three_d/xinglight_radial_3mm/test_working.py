import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("three_d/xinglight_radial_3mm")
        result = helper.run(**read(helper.examples[0]))
        self.assertTrue(result["triangles"])
        for actual, target in zip(result["bounds_mm"], [3.42, 3.8, 23.2]):
            self.assertAlmostEqual(actual, target, delta=0.03)
