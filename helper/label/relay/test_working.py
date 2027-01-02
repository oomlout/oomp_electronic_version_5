import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("label/relay")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(
            result,
            {
                "type": "RELAY",
                "package": "THT",
                "primary": "12 V coil",
                "details": ["SPDT", "HF32F/012-ZS3", "LCSC C3633"],
                "bip39": "cart theory season frame",
            },
        )
