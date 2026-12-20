import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("three_d/harwin_housing")
        result = helper.run(**read(helper.examples[0]))
        self.assertTrue(result["triangles"])
        for actual, target in zip(result["bounds_mm"], [2.74, 14, 2.5]):
            self.assertAlmostEqual(actual, target, delta=0.03)
