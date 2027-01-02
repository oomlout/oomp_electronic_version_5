import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/wire")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "WIRE",
                "package": "PROTOTYPING",
                "primary": "300 mm length",
                "details": ["alligator clip | to alligator clip", "bundle of 7"],
                "bip39": "primary drip atom ladder",
            },
        )
