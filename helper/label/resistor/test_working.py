import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/resistor")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "RESISTOR",
                "package": "0603",
                "primary": "1 kOhm",
                "details": ["0603WAF1001T5E", "LCSC C21190"],
                "bip39": "accuse later wise drift",
            },
        )
