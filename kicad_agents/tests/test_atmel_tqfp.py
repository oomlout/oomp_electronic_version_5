import copy
import unittest
from kicad_agents import kicad_library_agent as cad

PIN44 = (['PB5', 'PB6', 'PB7', '~{RESET}', 'VCC', 'GND', 'XTAL2', 'XTAL1']
         + [f'PD{i}' for i in range(8)] + ['VCC', 'GND']
         + [f'PC{i}' for i in range(8)] + ['AVCC', 'GND', 'AREF']
         + [f'PA{i}' for i in range(7, -1, -1)] + ['VCC', 'GND']
         + [f'PB{i}' for i in range(5)])
PIN64 = (['~{PEN}'] + [f'PE{i}' for i in range(8)] + [f'PB{i}' for i in range(8)]
         + ['PG3', 'PG4', '~{RESET}', 'VCC', 'GND', 'XTAL2', 'XTAL1']
         + [f'PD{i}' for i in range(8)] + ['PG0', 'PG1'] + [f'PC{i}' for i in range(8)]
         + ['PG2'] + [f'PA{i}' for i in range(7, -1, -1)] + ['VCC', 'GND']
         + [f'PF{i}' for i in range(7, -1, -1)] + ['AREF', 'GND', 'AVCC'])


class AtmelTqfpTest(unittest.TestCase):
    def test_pin_maps_and_distinct_avcc(self):
        masters = cad.Masters()
        for part, expected in [('ATmega16A-A', PIN44), ('ATmega32A-A', PIN44), ('ATmega128A-A', PIN64)]:
            symbol = masters.symbol('MCU_Microchip_ATmega:' + part)
            pins = {str(cad.sx.value(p, 'number')): p for unit in cad.sx.children(symbol, 'symbol')
                    for p in cad.sx.children(unit, 'pin')}
            self.assertEqual([str(cad.sx.value(pins[str(i)], 'name')) for i in range(1, len(expected) + 1)], expected)
            vcc = next(p for p in pins.values() if cad.sx.value(p, 'name') == 'VCC' and p[1] == 'power_in')
            avcc = next(p for p in pins.values() if cad.sx.value(p, 'name') == 'AVCC')
            self.assertNotEqual(cad.sx.child(vcc, 'at')[1:3], cad.sx.child(avcc, 'at')[1:3])

    def test_courtyards_and_changed_master(self):
        masters = cad.Masters()
        for count, body in [(44, 10), (64, 14)]:
            name = f'Package_QFP:TQFP-{count}_{body}x{body}mm_P0.8mm'
            master = cad.sx.parse(masters.footprint_path(name).read_text(encoding='utf8'))
            result = cad.atmel_tqfp_courtyard(master, count)
            self.assertEqual([cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')],
                             [cad.sx.dumps(p) for p in cad.sx.children(result, 'pad')])
            courtyard = [x for x in result if isinstance(x, list) and cad.sx.value(x, 'layer') == 'F.CrtYd']
            corner = body / 2 + .55
            self.assertTrue(any(abs(float(v)) == corner for x in courtyard for end in ('start', 'end')
                                for v in cad.sx.child(x, end)[1:3]))
            changed = copy.deepcopy(master)
            cad.sx.child(cad.sx.children(changed, 'pad')[0], 'size')[1] = cad.sx.Atom('1')
            with self.assertRaises(ValueError):
                cad.atmel_tqfp_courtyard(changed, count)
