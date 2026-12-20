import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("render/radial")
        result = helper.run(**read(helper.examples[0]))
        self.assertEqual(result["body"],[.016,.018,.022])
        self.assertEqual(result["ink"],[.78,.79,.76])
        with self.assertRaises(ValueError):
            helper.run(palette="unreviewed")
