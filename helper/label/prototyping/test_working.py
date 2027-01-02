import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/prototyping")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "PROTOTYPING",
                "package": "BREADBOARD",
                "primary": "170 point",
                "details": ["BREADBOARD", "white color"],
                "bip39": "road dial alien monitor",
            },
        )
