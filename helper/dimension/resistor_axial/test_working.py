import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
import hashlib
import json


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("dimension/resistor_axial")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(result, (22, 10))
        inputs = read(helper.examples[0])
        helper.run(**inputs)
        shapes = inputs["thing"]["svg_components"]
        self.assertEqual(len(shapes), 3)
        self.assertEqual(
            hashlib.sha256(json.dumps(shapes, sort_keys=True).encode()).hexdigest(),
            "649e8bd75c2b9c4f288f01547084c144e816778b36e292f8fa06bd9416db8b7d",
        )
