import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/semiconductor")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "IC",
                "package": "DIP 8",
                "primary": "LF353P",
                "details": ["dual jfet input op amp", "LCSC C5207"],
                "bip39": "reduce enact robust ready",
            },
        )
