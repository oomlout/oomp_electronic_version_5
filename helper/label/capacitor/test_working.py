import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/capacitor")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "CAPACITOR",
                "package": "0603",
                "primary": "100 nF",
                "details": ["50 V | X7R | +/-10%", "CC0603KRX7R9BB104", "LCSC C14663"],
                "bip39": "mind uncle impulse harsh",
            },
        )
