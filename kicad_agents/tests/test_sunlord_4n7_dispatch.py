import unittest
from pathlib import Path
from kicad_agents.specialized_render_dispatch import _sunlord_4n7_args

class SunlordDispatchTests(unittest.TestCase):
    def test_exact_part_is_allowlisted(self):
        part = 'electronic_inductor_0402_4_7_nano_henry'
        self.assertEqual(_sunlord_4n7_args(part, Path('staged')), ['--part', part, '--output', 'staged'])
    def test_other_part_is_rejected(self):
        with self.assertRaises(ValueError):
            _sunlord_4n7_args('electronic_other', Path('staged'))

if __name__ == '__main__':
    unittest.main()
