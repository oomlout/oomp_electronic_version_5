import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/heatsink")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "HEATSINK",
                "package": "15 5 10 5 21",
                "primary": "15.5*10.5*21",
                "details": ["Dimensions mm", "LCSC C4649"],
                "bip39": "sport fit tuna vital",
            },
        )
