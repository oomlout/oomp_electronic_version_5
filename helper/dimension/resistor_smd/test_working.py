import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
import hashlib
import json


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("dimension/resistor_smd")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(result, (22, 10))
        inputs = read(helper.examples[0])
        helper.run(**inputs)
        shapes = inputs["thing"]["svg_components"]
        self.assertEqual(len(shapes), 3)
        self.assertEqual(
            hashlib.sha256(json.dumps(shapes, sort_keys=True).encode()).hexdigest(),
            "232612571c57ab237e25f99a10a6a6e49107f82497f3b781ee8e4c4362085e17",
        )
