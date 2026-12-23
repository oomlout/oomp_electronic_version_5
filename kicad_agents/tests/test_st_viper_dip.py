import unittest
from pathlib import Path
from kicad_agents import kicad_library_agent as cad


class StViperDipTest(unittest.TestCase):
    def test_master_pinout(self):
        symbol = cad.Masters().symbol('Regulator_Switching:VIPer22ADIP-E')
        pins = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
                for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
        self.assertEqual(pins, {'1': ('S', 'passive'), '2': ('S', 'passive'),
                                '3': ('FB', 'input'), '4': ('VDD', 'power_in'),
                                '5': ('D', 'passive'), '6': ('D', 'passive'),
                                '7': ('D', 'passive'), '8': ('D', 'passive')})

    def test_partial_symbols_do_not_suggest_a_footprint(self):
        for number, product in [('12', 'viper12a-e'), ('22', 'viper22adip-e')]:
            key = f'electronic_ic_power_management_offline_switching_converter_dip_8_stmicroelectronics_viper{number}adipe'
            path = Path('parts') / key / 'data/kicad' / f'{key}.kicad_sym'
            symbol = cad.sx.child(cad.sx.parse(path.read_text(encoding='utf8')), 'symbol')
            props = {str(p[1]): str(p[2]) for p in cad.sx.children(symbol, 'property')}
            self.assertEqual(props['Footprint'], '')
            self.assertIn(product, props['Datasheet'])
            self.assertIn(f'viper{number}', props['Value'].lower())
