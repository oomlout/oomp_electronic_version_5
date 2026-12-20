import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
import hashlib
import json


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("dimension/crystal")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(result, (22, 10))
        inputs = read(helper.examples[0])
        helper.run(**inputs)
        shapes = inputs["thing"]["svg_components"]
        self.assertEqual(len(shapes), 3)
        self.assertEqual(
            hashlib.sha256(json.dumps(shapes, sort_keys=True).encode()).hexdigest(),
            "61f8ad9406d7369221fc1aa67455819f7de88d75e59c7b1b04c7b26893105d0b",
        )
