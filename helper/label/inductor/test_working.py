import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/inductor")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "INDUCTOR",
                "package": "0603",
                "primary": "10 uH",
                "details": ["AHW1608FE100KTF", "LCSC C6808014"],
                "bip39": "voice rapid clap donor",
            },
        )
