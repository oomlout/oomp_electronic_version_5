import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/led")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "LED",
                "package": "3528",
                "primary": "RED",
                "details": ["clear | Vf 2.2V", "145mcd~300mcd", "3528R", "LCSC C2305"],
                "bip39": "daring whip guess order",
            },
        )
