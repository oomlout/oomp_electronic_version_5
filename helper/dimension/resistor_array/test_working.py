import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
import hashlib
import json


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("dimension/resistor_array")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(result, (14, 10))
        inputs = read(helper.examples[0])
        helper.run(**inputs)
        shapes = inputs["thing"]["svg_components"]
        self.assertEqual(len(shapes), 10)
        self.assertEqual(
            hashlib.sha256(json.dumps(shapes, sort_keys=True).encode()).hexdigest(),
            "7f06f8207fdcc58816249a68e47675d2a0f2378f98f74e1c16e7ba88ad7688d5",
        )
