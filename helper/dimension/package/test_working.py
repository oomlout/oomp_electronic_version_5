import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
import hashlib
import json


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("dimension/package")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(result, (12.0, 10.0))
        inputs = read(helper.examples[0])
        helper.run(**inputs)
        shapes = inputs["thing"]["svg_components"]
        self.assertEqual(len(shapes), 3)
        self.assertEqual(
            hashlib.sha256(json.dumps(shapes, sort_keys=True).encode()).hexdigest(),
            "5d09d7171936d3b5e85aeff99921cd048baa8c3197edc7e6d656d296c2078833",
        )
