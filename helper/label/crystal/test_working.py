import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/crystal")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "CRYSTAL",
                "package": "2016",
                "primary": "26 MHz",
                "details": ["20 pF", "4 pin | SMD", "NX3225GD"],
                "bip39": "prepare stuff project clap",
            },
        )
