import unittest

from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_library_agent import kemet_0603_x5r_land_pattern


class Kemet0603LandPatternTests(unittest.TestCase):
    def test_recommended_lands_preserve_the_master(self):
        master = sx.parse('(footprint "test" (fp_rect (start -1.5 -0.7) (end 1.5 0.7) (layer "F.CrtYd")) (pad "1" smd roundrect (at -0.775 0) (size 0.9 0.95) (roundrect_rratio 0.25)) (pad "2" smd roundrect (at 0.775 0) (size 0.9 0.95) (roundrect_rratio 0.25)))')
        result = kemet_0603_x5r_land_pattern(master)
        pads = sx.children(result, 'pad')
        self.assertEqual([float(sx.child(p, 'at')[1]) for p in pads], [-0.8, 0.8])
        self.assertTrue(all([float(v) for v in sx.child(p, 'size')[1:3]] == [0.95, 1.0] for p in pads))
        self.assertTrue(all(str(p[3]) == 'rect' for p in pads))
        self.assertEqual([float(v) for v in sx.child(sx.children(result, 'fp_rect')[0], 'start')[1:3]], [-1.55, -0.75])
        self.assertEqual(str(sx.children(master, 'pad')[0][3]), 'roundrect')


if __name__ == '__main__':
    unittest.main()
