import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/fuse")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "FUSE",
                "package": "0402",
                "primary": "SMD0402-004-12",
                "details": ["RESETTABLE", "LCSC C48951238"],
                "bip39": "ozone door kidney coil",
            },
        )
