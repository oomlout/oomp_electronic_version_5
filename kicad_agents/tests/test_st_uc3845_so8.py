import copy
import unittest

from kicad_agents import kicad_library_agent as cad


class StUc3845So8Test(unittest.TestCase):
    def test_official_uc3845_pin_functions(self):
        symbol = cad.Masters().symbol('Regulator_Controller:UC3845_SOIC8')
        pins = {str(cad.sx.value(pin, 'number')): (str(cad.sx.value(pin, 'name')), str(pin[1]))
                for unit in cad.sx.children(symbol, 'symbol') for pin in cad.sx.children(unit, 'pin')}
        self.assertEqual(pins, {
            '1': ('COMP', 'passive'), '2': ('FB', 'input'), '3': ('CS', 'input'),
            '4': ('RC', 'passive'), '5': ('GND', 'power_in'), '6': ('OUT', 'output'),
            '7': ('VCC', 'power_in'), '8': ('VREF', 'power_out')})

    def test_courtyard_and_master_guard(self):
        masters = cad.Masters()
        path = masters.footprint_path('Package_SO:SOIC-8_3.9x4.9mm_P1.27mm')
        source = cad.sx.parse(path.read_text(encoding='utf8'))
        footprint = cad.ti_d8_courtyard(source)
        rect, = [r for r in cad.sx.children(footprint, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
        self.assertEqual(tuple(map(float, cad.sx.child(rect, 'start')[1:3])), (-3.7, -2.9))
        self.assertEqual(tuple(map(float, cad.sx.child(rect, 'end')[1:3])), (3.7, 2.9))
        pads = cad.sx.children(footprint, 'pad')
        self.assertEqual({str(p[1]) for p in pads}, {str(n) for n in range(1, 9)})
        self.assertTrue(all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.95, .6) for p in pads))
        altered = copy.deepcopy(source)
        cad.sx.child(cad.sx.children(altered, 'pad')[0], 'size')[1] = cad.sx.Atom('1.9')
        with self.assertRaises(ValueError):
            cad.ti_d8_courtyard(altered)
