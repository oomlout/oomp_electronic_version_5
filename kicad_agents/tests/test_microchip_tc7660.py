import copy
import unittest
from kicad_agents import kicad_library_agent as cad


class Tc7660ReviewTest(unittest.TestCase):
    def setUp(self):
        m = cad.Masters()
        self.symbol = m.symbol('Regulator_SwitchedCapacitor:ICL7660')
        path = m.footprint_path('Package_SO:SOIC-8_3.9x4.9mm_P1.27mm')
        self.footprint = cad.sx.parse(path.read_text(encoding='utf8'))

    def test_capacitor_terminals_and_pinout(self):
        cad.microchip_tc7660_symbol(self.symbol)
        pins = {str(cad.sx.value(p,'number')):(str(cad.sx.value(p,'name')),str(p[1]))
                for u in cad.sx.children(self.symbol,'symbol') for p in cad.sx.children(u,'pin')}
        self.assertEqual(pins,{'1':('NC','no_connect'),'2':('CAP+','passive'),'3':('GND','power_in'),
                               '4':('CAP-','passive'),'5':('VOUT','power_out'),'6':('LV','input'),
                               '7':('OSC','input'),'8':('V+','power_in')})
        positions = {str(p[1]): tuple(map(float, cad.sx.child(p, 'at')[1:3]))
                     for p in cad.sx.children(self.symbol, 'property') if p[1] in ('Reference', 'Value')}
        self.assertEqual(positions, {'Reference': (0, 15.24), 'Value': (0, 12.7)})

    def test_lands_and_courtyard(self):
        before = cad.sx.dumps(self.footprint)
        f = cad.microchip_tc7660_oa_lands(self.footprint)
        self.assertEqual(before,cad.sx.dumps(self.footprint))
        pads = cad.sx.children(f,'pad')
        self.assertEqual({str(p[1]) for p in pads},{str(i) for i in range(1,9)})
        self.assertTrue(all(tuple(map(float,cad.sx.child(p,'size')[1:3]))==(1.95,.8) for p in pads))
        rect, = [r for r in cad.sx.children(f,'fp_rect') if cad.sx.value(r,'layer')=='F.CrtYd']
        self.assertEqual(tuple(map(float,cad.sx.child(rect,'start')[1:3])),(-3.75,-2.95))
        self.assertEqual(tuple(map(float,cad.sx.child(rect,'end')[1:3])),(3.75,2.95))

    def test_changed_master_rejected(self):
        bad = copy.deepcopy(self.footprint)
        cad.sx.child(cad.sx.children(bad,'pad')[0],'size')[1] = cad.sx.Atom('1.9')
        with self.assertRaises(ValueError): cad.microchip_tc7660_oa_lands(bad)
        badsym = copy.deepcopy(self.symbol)
        pin = next(p for u in cad.sx.children(badsym,'symbol') for p in cad.sx.children(u,'pin'))
        cad.sx.child(pin,'name')[1] = cad.sx.q('changed')
        with self.assertRaises(ValueError): cad.microchip_tc7660_symbol(badsym)
