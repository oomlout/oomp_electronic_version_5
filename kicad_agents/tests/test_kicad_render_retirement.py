import tempfile
import unittest
from pathlib import Path

from kicad_agents.kicad_render_action import retire_inactive_footprint_previews


class FootprintPreviewRetirementTests(unittest.TestCase):
    def test_removed_variant_previews_are_retired_without_touching_other_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            names = [
                'kicad_footprint_hand_solder.svg',
                'kicad_footprint_hand_solder.png',
                'kicad_footprint_hand_solder_bare_square.png',
                'kicad_footprint_hand_solder_3d.png',
                'kicad_footprint_hand_solder.step',
                'kicad_footprint_machine_solder.png',
                'kicad_footprint_hand_solder_notes.txt',
            ]
            for name in names:
                (root / name).write_text('fixture', encoding='utf-8')
            self.assertTrue(retire_inactive_footprint_previews(root, {'machine_solder'}))
            self.assertEqual({p.name for p in root.iterdir()}, set(names[-2:]) | {'previous_generated'})
            for name in names[:-2]:
                self.assertEqual(len(list((root / 'previous_generated').rglob(name))), 1)
            self.assertFalse(retire_inactive_footprint_previews(root, {'machine_solder'}))


if __name__ == '__main__':
    unittest.main()
