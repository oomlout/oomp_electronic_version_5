import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("three_d/open_shunt")
        result = helper.run(**read(helper.examples[0]))
        self.assertTrue(result["triangles"])
        for actual, target in zip(result["bounds_mm"], [5, 2.38, 6]):
            self.assertAlmostEqual(actual, target, delta=0.03)
