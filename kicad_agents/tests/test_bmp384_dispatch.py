import unittest
from pathlib import Path
from kicad_agents.specialized_render_dispatch import _bmp384_args


class Bmp384DispatchTests(unittest.TestCase):
    def test_exact_part_is_allowlisted(self):
        target = Path('staged')
        self.assertEqual(_bmp384_args('electronic_ic_sensor_barometric_pressure_lga_10_bosch_sensortec_bmp384', target), ['--output', str(target)])

    def test_other_part_is_rejected(self):
        with self.assertRaises(ValueError):
            _bmp384_args('electronic_other', Path('staged'))


if __name__ == '__main__':
    unittest.main()
