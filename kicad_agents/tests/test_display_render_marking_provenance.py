import unittest
from unittest.mock import patch

from working_oomp_populate_display_render import renderer_supports_marking


class MarkingProvenanceTest(unittest.TestCase):
    def test_prefix_underline_requires_renderer_support(self):
        with patch('working_oomp_populate_display_render._renderer_source', return_value=b"marking.get('underline_character')"):
            self.assertFalse(renderer_supports_marking('old', {'underline_prefix': 2}))
            self.assertTrue(renderer_supports_marking('old', {'underline_character': 0}))

    def test_both_kinds_must_be_supported_if_both_are_requested(self):
        source = b'''marking.get("underline_prefix")\nmarking.get('underline_character')'''
        with patch('working_oomp_populate_display_render._renderer_source', return_value=source):
            self.assertTrue(renderer_supports_marking('new', {'underline_prefix': 2, 'underline_character': 0}))
        with patch('working_oomp_populate_display_render._renderer_source', return_value=b"marking.get('underline_prefix')"):
            self.assertFalse(renderer_supports_marking('old', {'underline_prefix': 2, 'underline_character': 0}))

    def test_no_underline_needs_no_source_inspection(self):
        with patch('working_oomp_populate_display_render._renderer_source') as source:
            self.assertTrue(renderer_supports_marking('hash', {}))
            source.assert_not_called()


if __name__ == '__main__':
    unittest.main()
