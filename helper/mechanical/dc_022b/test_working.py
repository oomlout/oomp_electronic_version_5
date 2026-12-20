import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
import hashlib


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("mechanical/dc_022b")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            hashlib.sha256(result.encode()).hexdigest(),
            "92093a04048cabeebfaccdc5ec18ca55432161af9bb5bbf45e034056665d5dfc",
        )
        self.assertIn("6.8", result)
