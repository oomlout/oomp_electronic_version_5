"""Regression checks for reviewed legacy part selections."""

import unittest

import working_oomp_populate as populate
import working_oomp_populate_extra_detail as details
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters, reviewed_masters


class ReviewedMasters(unittest.TestCase):
    def test_regeneration_preserves_reviewed_selections(self):
        selections = reviewed_masters()
        options = {populate.build_oomp_id(p): p for p in populate.legacy_options()}
        records = {key: options[key] for key in selections}
        details.main(extras=list(records.values()))
        for key, part in records.items():
            with self.subTest(key=key):
                add_kicad_details(part)
                cad = part["kicad"]
                self.assertIs(cad["allow_project_fallback"], False)
                for field in ("symbol", "machine_solder", "hand_solder"):
                    self.assertEqual(cad.get(field) or "", selections[key][field])

    def test_exact_ids_and_conflicts(self):
        prefix = "electronic_connector_header_long_2_54_mm_pitch_through_hole_"
        key = prefix + "40_pin"
        neighbor = prefix + "41_pin"
        records = {key: {}, neighbor: {}}
        apply_reviewed_masters(records)
        self.assertIn("1x40", records[key]["kicad"]["machine_solder"])
        self.assertEqual(records[neighbor], {})
        with self.assertRaisesRegex(ValueError, "conflicting symbol"):
            apply_reviewed_masters({key: {"kicad": {"symbol": "Other:Part"}}})

    def test_address_pin_variants(self):
        for suffix, expected in (
            ("_24lc16bt_i_sn", "AT24CS16-SSHM"),
            ("_at24c04c_sshm_t", "AT24CS04-SSHM"),
            ("_at24c128c_sshm_t", "24LC128"),
        ):
            row, = [v for k, v in reviewed_masters().items() if k.endswith(suffix)]
            self.assertEqual(row["symbol"], "Memory_EEPROM:" + expected)

    def test_diode_topologies_and_packages_are_not_interchanged(self):
        selections = reviewed_masters()
        cases = (
            ("_baw56", "Device:D_Dual_Series_AKC", "Package_TO_SOT_SMD:SOT-23"),
            ("_bav70", "Diode:BAV70", "Package_TO_SOT_SMD:SOT-23"),
            ("_psm712_lf_t7", "Diode:SM712_SOT23", "Package_TO_SOT_SMD:SOT-23"),
            ("_es2jb", "Device:D", "Diode_SMD:D_SMB"),
            ("_b5819w_sl", "Device:D_Schottky", "Diode_SMD:D_SOD-123"),
            ("_p6smb6_8ca_tr13", "Device:D_TVS", "Diode_SMD:D_SMB"),
            ("_esda6v1_5sc6", "Power_Protection:ESDA6V1-5SC6", "Package_TO_SOT_SMD:SOT-23-6"),
            ("_tl431bcdbzr", "Reference_Voltage:TL431DBZ", "Package_TO_SOT_SMD:SOT-23"),
            ("_tlv431bidbvr", "Reference_Voltage:TL431DBV", "Package_TO_SOT_SMD:SOT-23-5"),
        )
        for suffix, symbol, footprint in cases:
            with self.subTest(suffix=suffix):
                row, = [v for k, v in selections.items() if k.endswith(suffix)]
                self.assertEqual((row["symbol"], row["machine_solder"]), (symbol, footprint))

    def test_regulator_feedback_and_logic_gate_variants(self):
        selections = reviewed_masters()
        cases = (
            ("_sp6201em5_l_3_3_tr", "Regulator_Linear:TC1054"),
            ("_spx5205m5_l_3_3_tr", "Regulator_Linear:MIC5205-3.3YM5"),
            ("_spx5205m5_l_5_0_tr", "Regulator_Linear:MIC5205-5.0YM5"),
            ("_spx5205m5_l_tr", "Regulator_Linear:MIC5205YM5"),
            ("_hef4001bt_653", "4xxx:4001"),
            ("_hef4011bt_653", "4xxx:4011"),
            ("_hef40106bt_653", "4xxx:40106"),
        )
        for suffix, symbol in cases:
            with self.subTest(suffix=suffix):
                row, = [v for k, v in selections.items() if k.endswith(suffix)]
                self.assertEqual(row["symbol"], symbol)

        # The fixed-output part uses pin 4 for bypass; the adjustable part
        # uses the same physical pin for voltage feedback.
        from kicad_agents.kicad_library_agent import Masters, sx

        masters = Masters()
        for symbol, expected in (("MIC5205-3.3YM5", "BP"), ("MIC5205YM5", "ADJ")):
            master = masters.symbol("Regulator_Linear:" + symbol)
            pins = [pin for unit in sx.children(master, "symbol")
                    for pin in sx.children(unit, "pin")]
            pin4, = [pin for pin in pins if sx.value(pin, "number") == "4"]
            self.assertEqual(sx.value(pin4, "name"), expected)

    def test_ir2110_package_pinouts_are_distinct(self):
        from kicad_agents.kicad_library_agent import Masters, sx

        masters = Masters()
        for symbol, expected in (
            ("IR2110", {"5": "VS", "6": "VB", "7": "HO", "9": "VDD"}),
            ("IR2110S", {"5": "NC", "6": "VS", "7": "VB", "8": "HO", "11": "VDD"}),
        ):
            master = masters.symbol("Driver_FET:" + symbol)
            pins = {sx.value(pin, "number"): sx.value(pin, "name")
                    for unit in sx.children(master, "symbol")
                    for pin in sx.children(unit, "pin")}
            with self.subTest(symbol=symbol):
                for number, name in expected.items():
                    self.assertEqual(pins[number], name)

    def test_undersized_dip_courtyards_are_not_reselected(self):
        # These manufacturers specify bodies longer than the installed
        # standard DIP footprint's courtyard. A replacement may be selected
        # after its maximum body and courtyard have been verified.
        selections = reviewed_masters()
        for suffix in ("_lf347n", "_lm224n", "_lm348n", "_lm239n",
                       "_ir2110pbf", "_ir2112pbf", "_ir2113pbf",
                       "_cd4082be", "_cd4072be", "_cd4013be", "_cd4069ube",
                       "_cd4047be", "_cd4081be", "_cd4011be", "_cd4001be",
                       "_cd4071be", "_cd4066be"):
            matches = [v for k, v in selections.items() if k.endswith(suffix)]
            self.assertLessEqual(len(matches), 1)
            if matches:
                self.assertNotEqual(matches[0]["machine_solder"],
                                    "Package_DIP:DIP-14_W7.62mm")
        for suffix in ("_ir2101pbf", "_ir2153pbf"):
            matches = [v for k, v in selections.items() if k.endswith(suffix)]
            self.assertLessEqual(len(matches), 1)
            if matches:
                self.assertNotEqual(matches[0]["machine_solder"],
                                    "Package_DIP:DIP-8_W7.62mm")
        for suffix in ("_4n33m", "_4n25m", "_4n35m", "_moc3021m", "_moc3023m"):
            matches = [v for k, v in selections.items() if k.endswith(suffix)]
            self.assertLessEqual(len(matches), 1)
            if matches:
                self.assertNotEqual(matches[0]["machine_solder"],
                                    "Package_DIP:DIP-6_W7.62mm")

    def test_single_channel_optocoupler_is_not_confused_with_dual_channel(self):
        from kicad_agents.kicad_library_agent import Masters, sx

        selections = reviewed_masters()
        row, = [v for k, v in selections.items() if k.endswith("_6n137m")]
        master = Masters().symbol(row["symbol"])
        pins = {sx.value(pin, "number"): sx.value(pin, "name")
                for unit in sx.children(master, "symbol")
                for pin in sx.children(unit, "pin")}
        self.assertEqual({n: pins[n] for n in ("2", "3", "5", "6", "7", "8")},
                         {"2": "A", "3": "C", "5": "GND", "6": "VO",
                          "7": "EN", "8": "VCC"})
        # The installed 6N139 symbol is drawn as dual channel, unlike the
        # manufacturer's single-channel 6N139M pinout.
        for key, choice in selections.items():
            if key.endswith("_6n139m"):
                self.assertNotIn(choice["symbol"], ("Isolator:6N138", "Isolator:6N139"))

    def test_cd4052_tssop_has_dual_multiplexer_pinout(self):
        from kicad_agents.kicad_library_agent import Masters, sx

        row, = [v for k, v in reviewed_masters().items() if k.endswith("_cd4052bpwr")]
        self.assertEqual(row["machine_solder"], "Package_SO:TSSOP-16_4.4x5mm_P0.65mm")
        pins = {sx.value(pin, "number"): sx.value(pin, "name")
                for unit in sx.children(Masters().symbol(row["symbol"]), "symbol")
                for pin in sx.children(unit, "pin")}
        self.assertEqual(pins, {"1": "Y0", "2": "Y2", "3": "Y", "4": "Y3",
                                "5": "Y1", "6": "INH", "7": "VEE", "8": "VSS",
                                "9": "B", "10": "A", "11": "X3", "12": "X0",
                                "13": "X", "14": "X1", "15": "X2", "16": "VDD"})

    def test_bus_switch_terminals_are_bidirectional_when_selected(self):
        from kicad_agents.kicad_library_agent import Masters, sx

        for key, row in reviewed_masters().items():
            if not key.endswith("_sn74cbtd3384pwr"):
                continue
            master = Masters().symbol(row["symbol"])
            pins = {sx.value(pin, "number"): pin
                    for unit in sx.children(master, "symbol")
                    for pin in sx.children(unit, "pin")}
            for number in ("2", "3", "4", "5", "6", "7", "8", "9", "10", "11",
                           "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"):
                with self.subTest(pin=number):
                    self.assertIn(pins[number][1], ("passive", "bidirectional"))

    def test_winbond_w25q128jvsiq_uses_the_eight_pin_package(self):
        from kicad_agents.kicad_library_agent import Masters, sx

        row, = [v for k, v in reviewed_masters().items() if k.endswith("_w25q128jvsiq")]
        self.assertEqual(row["machine_solder"], "Package_SO:SOIC-8_5.3x5.3mm_P1.27mm")
        pins = {sx.value(pin, "number"): sx.value(pin, "name")
                for unit in sx.children(Masters().symbol(row["symbol"]), "symbol")
                for pin in sx.children(unit, "pin")}
        self.assertEqual(pins, {"1": "~{CS}", "2": "DO/IO_{1}", "3": "~{WP}/IO_{2}",
                                "4": "GND", "5": "DI/IO_{0}", "6": "CLK",
                                "7": "~{HOLD}/~{RESET}/IO_{3}", "8": "VCC"})

    def test_12mhz_crystal_ground_pins_and_recommended_lands(self):
        from kicad_agents.kicad_library_agent import Masters, sx

        row = reviewed_masters()["electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf"]
        masters = Masters()
        pins = {sx.value(pin, "number"): sx.value(pin, "name")
                for unit in sx.children(masters.symbol(row["symbol"]), "symbol")
                for pin in sx.children(unit, "pin")}
        self.assertEqual(pins, {"1": "1", "2": "G", "3": "3", "4": "G"})
        footprint = sx.parse(masters.footprint_path(row["machine_solder"]).read_text(encoding="utf8"))
        pads = {str(pad[1]): pad for pad in sx.children(footprint, "pad")}
        for number, position in {"1": (-1.1, 0.85), "2": (1.1, 0.85),
                                 "3": (1.1, -0.85), "4": (-1.1, -0.85)}.items():
            with self.subTest(pad=number):
                self.assertEqual(tuple(float(x) for x in sx.child(pads[number], "at")[1:3]), position)
                self.assertEqual(tuple(float(x) for x in sx.child(pads[number], "size")[1:3]), (1.4, 1.2))

