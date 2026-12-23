import copy
import unittest
from kicad_agents import kicad_library_agent as cad


class Rt9742Test(unittest.TestCase):
    def test_pinout_and_enable_polarity(self):
        symbol = cad.Masters().symbol('Power_Management:AP2171W')
        pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
                for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
        self.assertEqual(pins, {'1': ('OUT', 'power_out'), '2': ('GND', 'power_in'),
                                '3': ('~{FLG}', 'open_collector'), '4': ('EN', 'input'),
                                '5': ('IN', 'power_in')})

    def test_lead_tolerance_and_master_guard(self):
        path = cad.Masters().footprint_path('Package_TO_SOT_SMD:SOT-23-5')
        master = cad.sx.parse(path.read_text(encoding='utf8'))
        result = cad.richtek_rt9742_land_pattern(master)
        pads = cad.sx.children(result, 'pad')
        self.assertTrue(all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.325, .8) for p in pads))
        self.assertGreaterEqual(.8, .559 + 2 * (.95 - .838))
        self.assertGreaterEqual(.95 - .8, .149)
        rect, = [r for r in cad.sx.children(result, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
        self.assertEqual(tuple(map(float, cad.sx.child(rect, 'end')[1:3])), (2.05, 1.8))
        changed = copy.deepcopy(master)
        cad.sx.child(cad.sx.children(changed, 'pad')[0], 'size')[1] = cad.sx.Atom('1.3')
        with self.assertRaises(ValueError):
            cad.richtek_rt9742_land_pattern(changed)
