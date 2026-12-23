import copy
import unittest
from kicad_agents import kicad_library_agent as cad


class ExarSp706Test(unittest.TestCase):
    def test_soic_pinout_and_manual_reset(self):
        symbol = cad.Masters().symbol('Power_Supervisor:DIO705')
        cad.exar_sp706_symbol(symbol)
        pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
                for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
        self.assertEqual(pins, {'1': ('~{MR}', 'input'), '2': ('V_{CC}', 'power_in'),
                                '3': ('GND', 'power_in'), '4': ('PFI', 'input'),
                                '5': ('~{PFO}', 'output'), '6': ('WDI', 'input'),
                                '7': ('~{RESET}', 'output'), '8': ('~{WDO}', 'output')})

    def test_reject_changed_master(self):
        symbol = copy.deepcopy(cad.Masters().symbol('Power_Supervisor:DIO705'))
        pin = next(p for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin'))
        cad.sx.child(pin, 'name')[1] = cad.sx.q('changed')
        with self.assertRaises(ValueError):
            cad.exar_sp706_symbol(symbol)
