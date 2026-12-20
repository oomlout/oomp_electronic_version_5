import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
import hashlib
import json


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("dimension/mounting_hole")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(result, (22, 10))
        inputs = read(helper.examples[0])
        helper.run(**inputs)
        shapes = inputs["thing"]["svg_components"]
        self.assertEqual(len(shapes), 1)
        self.assertEqual(
            hashlib.sha256(json.dumps(shapes, sort_keys=True).encode()).hexdigest(),
            "f2b0c681bca17213bba689580812147c81e6670f143d9f1a4fc7ba915b5839e4",
        )
