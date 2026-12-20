import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
import hashlib
import json


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("dimension/header_2_54")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(result, (2.1653543307086616, 22))
        inputs = read(helper.examples[0])
        helper.run(**inputs)
        shapes = inputs["thing"]["svg_components"]
        self.assertEqual(len(shapes), 30)
        self.assertEqual(
            hashlib.sha256(json.dumps(shapes, sort_keys=True).encode()).hexdigest(),
            "618ac44fd3052b05a7aa58d8bc056dcf8a9bd7596748764e1a0de8667965527c",
        )
