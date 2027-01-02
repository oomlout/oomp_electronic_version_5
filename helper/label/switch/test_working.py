import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/switch")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "SWITCH",
                "package": "SMD",
                "primary": "DIP SWITCH",
                "details": [
                    "SPST | 08 pos",
                    "25mA | 24V",
                    "HAD-08HWAG-R",
                    "LCSC C4682",
                ],
                "bip39": "mad chronic rocket snow",
            },
        )
