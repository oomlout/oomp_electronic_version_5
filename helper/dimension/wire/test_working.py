import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
import hashlib
import json


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("dimension/wire")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(result, (22, 10))
        inputs = read(helper.examples[0])
        helper.run(**inputs)
        shapes = inputs["thing"]["svg_components"]
        self.assertEqual(len(shapes), 5)
        self.assertEqual(
            hashlib.sha256(json.dumps(shapes, sort_keys=True).encode()).hexdigest(),
            "b23c936c990cb268de8e6bd84455a1468b3754d90dccfbc68957bf6abddf084b",
        )
