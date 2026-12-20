import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("three_d/kicad_step")
        result = helper.run(**read(helper.examples[0]))
        self.assertTrue(result["triangles"])
        for actual, expected in zip(result["bounds_mm"], [1.6, 0.8, 0.45]):
            self.assertAlmostEqual(actual, expected, delta=0.015)
