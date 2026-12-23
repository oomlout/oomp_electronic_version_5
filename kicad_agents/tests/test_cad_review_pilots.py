"""Rebuild the December CAD examples in isolation from the live catalogue."""

from pathlib import Path
import tempfile
import unittest

import yaml

import working_oomp_populate as populate
import working_oomp_populate_extra_detail as extras
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_kicad_reviewed import reviewed_masters
from kicad_agents.kicad_library_agent import Masters, build_part, library_current, package_libraries, sx


TIMERS = {
    'electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr': 'Timer:NE555D',
    'electronic_ic_timer_555_timer_soic_8_texas_instruments_tlc555cd': 'Timer:TLC555xD',
}
FUSES = {
    'electronic_fuse_0805_resettable_6_volt_0_5_amp_1_amp': '0805_2012Metric',
    'electronic_fuse_1210_resettable_6_volt_2_amp_4_amp': '1210_3225Metric',
}
ARRAYS = {f'electronic_resistor_array_4_x_0402_convex_{value}_ohm_8_pin' for value in (330, 510)}
HOLES = {'mechanical_mounting_hole_3_mm_round_plated': 3.0,
         'mechanical_mounting_hole_3_2_mm_round_plated': 3.2}
PILOTS = set(TIMERS) | set(FUSES) | ARRAYS | set(HOLES)


class CadReviewPilots(unittest.TestCase):
    def test_plating_and_diameter_are_exact(self):
        for style, plating, diameter, symbol in [
            ('round', 'unplated', 3.2, 'Mechanical:MountingHole'),
            ('round', 'plated', 3.302, ''),
            ('slot', 'plated', 3.0, ''),
        ]:
            part = dict(taxonomy_1='mechanical', taxonomy_2='mounting_hole',
                        hole_style=style, hole_plating=plating, hole_diameter_mm=diameter)
            add_kicad_details(part)
            self.assertEqual(part['kicad']['symbol'], symbol)

    def test_generated_pins_pads_and_package(self):
        try:
            masters = Masters()
        except FileNotFoundError as error:
            self.skipTest(str(error))
        parts = {populate.build_oomp_id(p): p for p in populate.legacy_options()}
        records = [parts[key] for key in sorted(PILOTS)]
        extras.main(extras=records)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            pending = TIMERS.keys() & decisions().keys()
            released = TIMERS.keys() - pending
            self.assertTrue(released <= reviewed_masters().keys())
            for key in sorted(PILOTS):
                with self.subTest(part=key):
                    part = parts[key]
                    add_kicad_details(part)
                    part['md5_6_alpha_upper'] = 'ABC123'
                    path = root / 'parts' / key
                    path.mkdir(parents=True)
                    (path / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf-8')
                    m = build_part(path, masters, {})
                    if key in pending:
                        self.assertEqual(m['status'], 'needs_review', m['issues'])
                        self.assertFalse(m['assets'])
                        self.assertNotIn('kicad_review_blocked', part)
                        self.assertIn('re-ingestion', m['issues'][0])
                        continue
                    self.assertEqual(m['status'], 'complete', m['issues'])
                    self.assertTrue(library_current(part, path, masters, {}))
                    self.check_assets(key, path / 'data/kicad', m, masters)
            result = package_libraries(root / 'parts', root / 'package')
            added = sum(2 + bool(reviewed_masters()[key]['hand_solder']) for key in released)
            self.assertEqual(result, {'parts': 8, 'assets': 16 + added, 'needs_review': len(pending)})

    def check_assets(self, key, folder, manifest, masters):
        assets = {a['kind']: a for a in manifest['assets']}
        def read(kind):
            return sx.parse((folder / assets[kind]['file']).read_text(encoding='utf-8'))
        symbol, = sx.children(read('symbol'), 'symbol')
        self.assertEqual(symbol[1], key)
        self.assertEqual(sx.property_value(symbol, 'Footprint'), 'OOMP_MachineSolder:' + key)
        pins = {int(sx.value(p, 'number')): sx.value(p, 'name')
                for unit in sx.children(symbol, 'symbol') for p in sx.children(unit, 'pin')}
        expected_hand = bool(reviewed_masters()[key]['hand_solder']) if key in TIMERS else key not in ARRAYS
        self.assertEqual('hand_solder' in assets, expected_hand)
        for variant in set(assets) - {'symbol'}:
            pads = sx.children(read(variant), 'pad')
            master = masters.footprint_path(assets[variant]['source'])
            original = sx.parse(master.read_text(encoding='utf-8'))
            self.assertEqual(pads, sx.children(original, 'pad'))
            self.assertCountEqual([int(p[1]) for p in pads], list(pins))
            if key in HOLES:
                self.assertEqual(assets['symbol']['source'], 'Mechanical:MountingHole_Pad')
                pad, = pads
                self.assertEqual(pad[2:4], ['thru_hole', 'circle'])
                self.assertEqual(float(sx.value(pad, 'drill')), HOLES[key])
                self.assertEqual(list(map(float, sx.child(pad, 'size')[1:])), [2 * HOLES[key]] * 2)
            if key in FUSES:
                self.assertEqual(assets['symbol']['source'], 'Device:Polyfuse')
                self.assertEqual(set(pins), {1, 2})
                self.assertTrue(master.stem.startswith('Fuse_' + FUSES[key]))
                self.assertEqual('HandSolder' in master.stem, variant == 'hand_solder')
            if key in TIMERS:
                self.assertEqual(assets['symbol']['source'], TIMERS[key])
                self.assertEqual(master.stem, 'SOIC-8_3.9x4.9mm_P1.27mm')
                self.assertEqual([pins[n] for n in range(1, 9)],
                                 ['GND', 'TRIG', 'OUT', '~{RST}', 'CONT', 'THRES', 'DISCH', 'VCC'])
            if key in ARRAYS:
                self.assertEqual(assets['symbol']['source'], 'Device:R_Pack04')
                self.assertEqual(master.stem, 'R_Array_Convex_4x0402')
                coords = {int(p[1]): list(map(float, sx.child(p, 'at')[1:3])) for p in pads}
                for n in range(1, 5):
                    self.assertEqual((pins[n], pins[9-n]), (f'R{n}.1', f'R{n}.2'))
                    x, y = coords[n]
                    self.assertEqual(coords[9-n], [-x, y])
