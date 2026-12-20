import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestHelper(unittest.TestCase):
    def test_example(self):
        helper = registry().require("three_d/xinglight_radial_3mm_corrected")
        result = helper.run(**read(helper.examples[0]))
        from helper.three_d.reviewed import verify
        verify(read(helper.examples[0])["part_id"], result)
        self.assertTrue(result["triangles"])
        with self.assertRaises(ValueError):
            helper.module().geometry("unknown")
