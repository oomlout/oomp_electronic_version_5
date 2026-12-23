import copy
import unittest
from kicad_agents import kicad_library_agent as cad


class AttinySoic14ReviewTest(unittest.TestCase):
    def setUp(self):
        self.masters = cad.Masters()
        path = self.masters.footprint_path('Package_SO:SOIC-14_3.9x8.7mm_P1.27mm')
        self.footprint = cad.sx.parse(path.read_text(encoding='utf8'))

    def test_both_device_symbols(self):
        names = ['VDD','PA4','PA5','PA6','PA7','PB3','PB2','PB1','PB0',
                 '~{RESET}/PA0','PA1','PA2','PA3','GND']
        for number in ('404','1604'):
            with self.subTest(number=number):
                s = self.masters.symbol(f'MCU_Microchip_ATtiny:ATtiny{number}-SS')
                cad.microchip_attiny_soic14_vdd(s)
                pins = {str(cad.sx.value(p,'number')):(str(cad.sx.value(p,'name')),str(p[1]))
                        for u in cad.sx.children(s,'symbol') for p in cad.sx.children(u,'pin')}
                self.assertEqual([pins[str(i)][0] for i in range(1,15)],names)
                self.assertTrue(all(pins[str(i)][1]=='bidirectional' for i in range(2,14)))
                self.assertTrue(all(pins[str(i)][1]=='power_in' for i in (1,14)))

    def test_recommended_lands_courtyard(self):
        before = cad.sx.dumps(self.footprint)
        f = cad.microchip_soic14_sl_lands(self.footprint)
        self.assertEqual(before,cad.sx.dumps(self.footprint))
        pads = cad.sx.children(f,'pad')
        self.assertEqual({str(p[1]) for p in pads},{str(i) for i in range(1,15)})
        self.assertTrue(all(tuple(map(float,cad.sx.child(p,'size')[1:3]))==(1.55,.6) for p in pads))
        self.assertEqual({abs(float(cad.sx.child(p,'at')[1])) for p in pads},{2.7})
        rect, = [r for r in cad.sx.children(f,'fp_rect') if cad.sx.value(r,'layer')=='F.CrtYd']
        self.assertEqual(tuple(map(float,cad.sx.child(rect,'start')[1:3])),(-3.75,-4.8))
        self.assertEqual(tuple(map(float,cad.sx.child(rect,'end')[1:3])),(3.75,4.8))

    def test_changed_masters_rejected(self):
        bad = copy.deepcopy(self.footprint)
        cad.sx.child(cad.sx.children(bad,'pad')[0],'size')[1] = cad.sx.Atom('1.9')
        with self.assertRaises(ValueError): cad.microchip_soic14_sl_lands(bad)
        badsym = self.masters.symbol('MCU_Microchip_ATtiny:ATtiny404-SS')
        pin = next(p for u in cad.sx.children(badsym,'symbol') for p in cad.sx.children(u,'pin'))
        cad.sx.child(pin,'name')[1] = cad.sx.q('changed')
        with self.assertRaises(ValueError): cad.microchip_attiny_soic14_vdd(badsym)
