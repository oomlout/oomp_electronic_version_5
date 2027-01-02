import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/connector")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "CONNECTOR",
                "package": "HEADER",
                "primary": "10 pin",
                "details": ["2.54 mm pitch | THT", "2.54-1*10P针", "LCSC C57369"],
                "bip39": "run detail scare style",
            },
        )
