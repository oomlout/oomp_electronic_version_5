import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/generic")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "BATTERY",
                "package": "COIN CELL",
                "primary": "ML414H",
                "details": ["6.8 mm"],
                "bip39": "mention better solve health",
            },
        )
