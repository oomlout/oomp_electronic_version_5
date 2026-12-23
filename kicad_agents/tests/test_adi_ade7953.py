import copy
import unittest
from kicad_agents import kicad_library_agent as cad


class Ade7953Test(unittest.TestCase):
    def test_pin_types_and_programmable_output(self):
        symbol = cad.Masters().symbol('Sensor:ADE7953xCP')
        cad.adi_ade7953_symbol(symbol)
        pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
                for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
        self.assertEqual(len(pins), 29)
        self.assertEqual(pins['13'], ('REF', 'passive'))
        self.assertEqual(pins['20'], ('REVP', 'output'))
        self.assertEqual(pins['22'], ('~{IRQ}', 'output'))
        self.assertEqual(pins['27'], ('MOSI/SCL/RX', 'bidirectional'))
        self.assertEqual(pins['29'], ('EP', 'passive'))

    def test_rejects_changed_master(self):
        symbol = copy.deepcopy(cad.Masters().symbol('Sensor:ADE7953xCP'))
        pin = next(p for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin'))
        cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
        with self.assertRaises(ValueError):
            cad.adi_ade7953_symbol(symbol)
