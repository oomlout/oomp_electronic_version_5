import copy
import unittest
from kicad_agents import kicad_library_agent as cad


class Ads1219ReviewTest(unittest.TestCase):
    def setUp(self):
        masters = cad.Masters()
        self.symbol = masters.symbol('Analog_ADC:ADS1220xPW')
        path = masters.footprint_path('Package_SO:TSSOP-16_4.4x5mm_P0.65mm')
        self.footprint = cad.sx.parse(path.read_text(encoding='utf8'))

    def test_symbol_pin_functions(self):
        cad.ti_ads1219_pw_symbol(self.symbol)
        pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
                for u in cad.sx.children(self.symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
        names = ['A0','A1','~{RESET}','DGND','AGND','AIN3','AIN2','REFN',
                 'REFP','AIN1','AIN0','AVDD','DVDD','~{DRDY}','SDA','SCL']
        self.assertEqual([pins[str(i)][0] for i in range(1,17)], names)
        self.assertEqual(pins['14'][1], 'open_collector')
        self.assertEqual(pins['15'][1], 'bidirectional')
        self.assertEqual(pins['16'][1], 'input')
        keywords, = [p for p in cad.sx.children(self.symbol, 'property') if str(p[1]) == 'ki_keywords']
        self.assertEqual(str(keywords[2]), 'adc i2c')

    def test_example_lands_and_courtyard(self):
        before = cad.sx.dumps(self.footprint)
        result = cad.ti_pw16_example_lands(self.footprint)
        self.assertEqual(before, cad.sx.dumps(self.footprint))
        pads = cad.sx.children(result, 'pad')
        self.assertEqual({str(p[1]) for p in pads}, {str(i) for i in range(1,17)})
        self.assertTrue(all(tuple(map(float, cad.sx.child(p,'size')[1:3])) == (1.5,.45) for p in pads))
        self.assertEqual({abs(float(cad.sx.child(p,'at')[1])) for p in pads}, {2.9})
        rect, = [r for r in cad.sx.children(result,'fp_rect') if cad.sx.value(r,'layer') == 'F.CrtYd']
        self.assertEqual(tuple(map(float, cad.sx.child(rect,'start')[1:3])), (-3.9,-3.0))
        self.assertEqual(tuple(map(float, cad.sx.child(rect,'end')[1:3])), (3.9,3.0))

    def test_master_changes_are_rejected(self):
        bad = copy.deepcopy(self.footprint)
        cad.sx.child(cad.sx.children(bad, 'pad')[0], 'size')[1] = cad.sx.Atom('1.4')
        with self.assertRaises(ValueError): cad.ti_pw16_example_lands(bad)
        badsym = copy.deepcopy(self.symbol)
        pin = next(p for u in cad.sx.children(badsym,'symbol') for p in cad.sx.children(u,'pin'))
        cad.sx.child(pin,'name')[1] = cad.sx.q('changed')
        with self.assertRaises(ValueError): cad.ti_ads1219_pw_symbol(badsym)
