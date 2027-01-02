import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/display")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "DISPLAY",
                "package": "LCD",
                "primary": "XL-1608UYC-06",
                "details": ["character | BACKLIGHT YELLOW", "LCSC C965802"],
                "bip39": "undo grab harbor control",
            },
        )
