import copy
import unittest

from kicad_agents import kicad_library_agent as cad


class OnsemiVhct244aLandsTest(unittest.TestCase):
    def setUp(self):
        path = cad.Masters().footprint_path('Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm')
        self.master = cad.sx.parse(path.read_text(encoding='utf8'))

    def test_lands_courtyard_and_master_are_preserved(self):
        original = cad.sx.dumps(self.master)
        result = cad.onsemi_948aq_compatible_lands(self.master)
        self.assertEqual(original, cad.sx.dumps(self.master))
        pads = cad.sx.children(result, 'pad')
        self.assertEqual({str(p[1]) for p in pads}, {str(i) for i in range(1, 21)})
        self.assertTrue(all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.78, .42) for p in pads))
        self.assertEqual({abs(float(cad.sx.child(p, 'at')[1])) for p in pads}, {2.97})
        rect, = [r for r in cad.sx.children(result, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
        self.assertEqual(tuple(map(float, cad.sx.child(rect, 'start')[1:3])), (-4.15, -3.75))
        self.assertEqual(tuple(map(float, cad.sx.child(rect, 'end')[1:3])), (4.15, 3.75))

    def test_changed_master_rejected(self):
        changed = copy.deepcopy(self.master)
        cad.sx.child(cad.sx.children(changed, 'pad')[0], 'size')[1] = cad.sx.Atom('1.5')
        with self.assertRaises(ValueError):
            cad.onsemi_948aq_compatible_lands(changed)
