"""Regression checks for reviewed legacy part selections."""

import unittest

import working_oomp_populate as populate
import working_oomp_populate_extra_detail as details
import working_oomp_populate_unmatched_extra as unmatched
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_reviewed import apply_reviewed_masters, reviewed_masters


class ReviewedMasters(unittest.TestCase):
    def test_bq24070_review_is_exact_and_other_power_parts_stay_guarded(self):
        from unittest.mock import patch
        key = 'electronic_ic_power_management_battery_charger_ic_qfn_20_ep_texas_instruments_bq24070rhlr'
        parts = {key: {}}
        apply_reviewed_masters(parts)
        self.assertTrue(parts[key]['kicad_ti_power_review_verified'])
        row = dict(reviewed_masters()[key], machine_solder='Package_DFN_QFN:unverified')
        with patch('working_oomp_populate_kicad_reviewed.reviewed_masters', return_value={key: row}):
            with self.assertRaises(ValueError):
                apply_reviewed_masters({key: {}})
        part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'tps5430ddar'}
        add_kicad_details(part)
        self.assertIn('TI power IC requires', part['kicad_review_blocked'])

    def test_so8_mosfet_review_guards_are_part_specific(self):
        for manufacturer, suffix in [
            ('infineon_technologies', 'irf7413trpbf'),
            ('infineon_technologies', 'irf7832trpbf'),
            ('infineon_technologies', 'irf7404trpbf'),
            ('infineon_technologies', 'irf7416trpbf'),
            ('apec_advanced_power_elec', 'ap4435gm'),
            ('apec_advanced_power_elec', 'ap4953gm'),
            ('onsemi', 'fds4935bz'),
        ]:
            with self.subTest(suffix=suffix):
                part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'transistor',
                        'taxonomy_14': manufacturer, 'taxonomy_15': suffix}
                add_kicad_details(part)
                self.assertIn('numbered transistor functions', part['kicad_review_blocked'])

    def test_ap2112_and_tl494_package_guards(self):
        for manufacturer, suffix, issue in [
                ('diodes', 'ap2112k_3_3', 'exact orderable suffix'),
                ('texas_instruments', 'tl494cn', 'lead-hole')]:
            with self.subTest(suffix=suffix):
                part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                        'taxonomy_14': manufacturer, 'taxonomy_15': suffix}
                add_kicad_details(part)
                self.assertIn(issue, part['kicad_review_blocked'])

    def test_ti_tl431_and_tl594_remain_guarded_until_verified(self):
        for suffix, issue in [('tl431aclp', 'manufacturer-specific LP pin order'),
                              ('tl594cdr', 'verified symbol')]:
            with self.subTest(suffix=suffix):
                part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                        'taxonomy_14': 'texas_instruments', 'taxonomy_15': suffix}
                add_kicad_details(part)
                self.assertIn(issue, part['kicad_review_blocked'])

    def test_ap2127_fixed_output_has_nc_pin_and_guard(self):
        import working_oomp_populate_ic_extra as ic_extra
        key = 'electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1'
        parts = {key: {}}
        ic_extra.main(extras_dict=parts)
        self.assertEqual(parts[key]['pins']['pin_4']['name'], 'nc')
        self.assertEqual(parts[key]['pins']['pin_4']['type'], 'no_connect')
        part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'diodes', 'taxonomy_15': 'ap2127k_3_3trg1'}
        add_kicad_details(part)
        self.assertIn('pin 4 no-connect', part['kicad_review_blocked'])

    def test_pca9554pw_datasheet_power_labels_and_clearance_guard(self):
        key = 'electronic_ic_logic_io_expander_tssop_16_texas_instruments_pca9554pw'
        parts = {key: {}}
        unmatched.main(extras_dict=parts)
        self.assertEqual(parts[key]['pins']['pin_8']['name'], 'GND')
        self.assertEqual(parts[key]['pins']['pin_16']['name'], 'VCC')
        base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'pca9554pw'}
        part = dict(base)
        add_kicad_details(part)
        self.assertIn('protrusion clearance', part['kicad_review_blocked'])
        reviewed = {**base, 'kicad_pca9554pw_review_verified': True}
        add_kicad_details(reviewed)
        self.assertNotIn('kicad_review_blocked', reviewed)

    def test_cd4016bm96_footprint_clearance_guard(self):
        base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'cd4016bm96'}
        part = dict(base)
        add_kicad_details(part)
        self.assertIn('protrusion clearance', part['kicad_review_blocked'])
        reviewed = {**base, 'kicad_cd4016bm96_review_verified': True}
        add_kicad_details(reviewed)
        self.assertNotIn('kicad_review_blocked', reviewed)

    def test_wch_usb_converters_remain_guarded_and_ch342_exposes_ground(self):
        key = 'electronic_ic_converter_usb_to_serial_converter_qfn_24_wch_ch342f'
        parts = {key: {}}
        unmatched.main(extras_dict=parts)
        self.assertEqual(parts[key]['pins']['pin_0']['number'], '0')
        self.assertEqual(parts[key]['pins']['pin_0']['name'], 'GND')
        self.assertEqual(parts[key]['pins']['pin_14']['name'], 'DSR1/TNOW1')
        self.assertIn('Display diagram omits EP0', parts[key]['dimension_reference']['notes'])
        self.assertIn('2.8 mm land', parts[key]['dimension_reference']['notes'])
        for mpn in ('ch340e', 'ch342f'):
            part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                    'taxonomy_14': 'wch', 'taxonomy_15': mpn}
            add_kicad_details(part)
            self.assertIn('exact package drawing', part['kicad_review_blocked'])

    def test_ads1219_tssop_pin_names_and_guard(self):
        key = 'electronic_ic_converter_analog_to_digital_converter_tssop_16_texas_instruments_ads1219ipw'
        parts = {key: {}}
        unmatched.main(extras_dict=parts)
        self.assertEqual([parts[key]['pins'][f'pin_{n}']['name'] for n in range(1, 17)],
                         ['A0', 'A1', 'RESET', 'DGND', 'AGND', 'AIN3', 'AIN2', 'REFN',
                          'REFP', 'AIN1', 'AIN0', 'AVDD', 'DVDD', 'DRDY', 'SDA', 'SCL'])
        base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'ads1219ipw'}
        part = dict(base)
        add_kicad_details(part)
        self.assertIn('TSSOP-specific symbol', part['kicad_review_blocked'])
        reviewed = {**base, 'kicad_ads1219_review_verified': True}
        add_kicad_details(reviewed)
        self.assertNotIn('kicad_review_blocked', reviewed)

    def test_cy8cmbr3102_pin_names_and_guard(self):
        key = 'electronic_ic_capacitive_touch_controller_controller_soic_8_infineon_cy8cmbr3102'
        parts = {key: {}}
        unmatched.main(extras_dict=parts)
        self.assertEqual([parts[key]['pins'][f'pin_{n}']['name'] for n in range(1, 9)],
                         ['I2C_SCL', 'CMOD', 'VCC', 'VDD', 'VSS',
                          'CS1/PS1/GPO0/SH', 'CS0/PS0', 'I2C_SDA'])
        base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'infineon', 'taxonomy_15': 'cy8cmbr3102'}
        part = dict(base)
        add_kicad_details(part)
        self.assertIn('exact SOIC order code', part['kicad_review_blocked'])
        reviewed = {**base, 'kicad_cy8cmbr3102_review_verified': True}
        add_kicad_details(reviewed)
        self.assertNotIn('kicad_review_blocked', reviewed)

    def test_my1690x_pin_names_and_guard(self):
        key = 'electronic_ic_audio_audio_player_so_16_my_semi_my1690x_16s'
        parts = {key: {}}
        unmatched.main(extras_dict=parts)
        self.assertEqual([parts[key]['pins'][f'pin_{n}']['name'] for n in range(1, 17)],
                         ['DACR', 'BUSY', 'GND', 'DC5V', '3V3', 'SD_CLK', 'SD_CMD',
                          'SD_DAT', 'VCOM', 'DM', 'DP', 'RX', 'TX', 'AGND', 'VPN', 'DACL'])
        base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'my_semi', 'taxonomy_15': 'my1690x_16s'}
        part = dict(base)
        add_kicad_details(part)
        self.assertIn('manufacturer identity', part['kicad_review_blocked'])
        reviewed = {**base, 'kicad_my1690x_review_verified': True}
        add_kicad_details(reviewed)
        self.assertNotIn('kicad_review_blocked', reviewed)

    def test_esp12s_identity_and_geometry_guard(self):
        base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'espressif', 'taxonomy_15': 'esp_12s'}
        part = dict(base)
        add_kicad_details(part)
        self.assertIn('exact module identity', part['kicad_review_blocked'])
        reviewed = {**base, 'kicad_esp12s_review_verified': True}
        add_kicad_details(reviewed)
        self.assertNotIn('kicad_review_blocked', reviewed)

    def test_winbond_ux_two_row_drawing_and_guard(self):
        key = 'electronic_ic_memory_spi_nor_flash_uson_8_winbond_w25q16jvuxiq'
        parts = {key: {}}
        unmatched.main(extras_dict=parts)
        drawing = parts[key]['package_drawing']
        self.assertEqual(drawing['body'], [3.0, 2.0])
        self.assertEqual([(p[0], p[1]) for p in drawing['pins']],
                         [('1', 'left'), ('8', 'right'), ('2', 'left'), ('7', 'right'),
                          ('3', 'left'), ('6', 'right'), ('4', 'left'), ('5', 'right')])
        self.assertEqual([p[3] for p in drawing['pins'][::2]], [0.75, 0.25, -0.25, -0.75])
        part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'winbond', 'taxonomy_15': 'w25q16jvuxiq',
                'kicad': {'symbol': 'Memory_Flash:W25Q32JVZP'}}
        add_kicad_details(part)
        self.assertEqual(part['kicad']['symbol'], 'Memory_Flash:W25Q16JVSS')
        self.assertIn('eight-terminal footprint', part['kicad_review_blocked'])

    def test_attiny_generated_port_mapping(self):
        for number in ('attiny404_ssnr', 'attiny1604_ssnr'):
            with self.subTest(part=number):
                key = 'electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_' + number
                parts = {key: {}}
                unmatched.main(extras_dict=parts)
                self.assertEqual([parts[key]['pins'][f'pin_{n}']['name'] for n in range(1, 15)],
                                 ['VDD', 'PA4', 'PA5', 'PA6', 'PA7', 'PB3', 'PB2',
                                  'PB1', 'PB0', 'PA0', 'PA1', 'PA2', 'PA3', 'GND'])

    def test_attiny404_soic_clearance_guard(self):
        footprint = 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm'
        for number in ('attiny404_ssnr', 'attiny1604_ssnr'):
            for field in ('machine_solder', 'hand_solder'):
                with self.subTest(part=number, field=field):
                    base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                            'taxonomy_14': 'microchip', 'taxonomy_15': number}
                    part = {**base, 'kicad': {field: footprint}}
                    add_kicad_details(part)
                    self.assertIn('manufacturer land pattern', part['kicad_review_blocked'])
                    replacement = {**base, 'kicad': {field: 'Verified:replacement'}}
                    add_kicad_details(replacement)
                    self.assertNotIn('kicad_review_blocked', replacement)

    def test_huaneng_buzzer_requires_explicit_review(self):
        for number in ('hnd_2310b', 'hnd_2319', 'hnd_3015b'):
            with self.subTest(part=number):
                base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'buzzer',
                        'taxonomy_14': 'jiangsu_huaneng_elec', 'taxonomy_15': number}
                part = dict(base)
                add_kicad_details(part)
                self.assertIn('polarity', part['kicad_review_blocked'])
                verified = {**base, 'kicad_buzzer_review_verified': True}
                add_kicad_details(verified)
                self.assertNotIn('kicad_review_blocked', verified)

    def test_capacitor_identity_guards(self):
        tantalum = {'taxonomy_1': 'electronic', 'taxonomy_2': 'capacitor',
                    'taxonomy_3': '3216_avx_a', 'taxonomy_4': 'tantalum',
                    'taxonomy_5': '4_7_micro_farad', 'taxonomy_6': '16_volt',
                    'part_number_manufacturer': 'CA45-B016K476T'}
        add_kicad_details(tantalum)
        self.assertIn('conflicts', tantalum['kicad_review_blocked'])
        for size, value, voltage in (
            ('6_3_mm_diameter_7_7_mm_tall', '220_micro_farad', '10_volt'),
            ('8_mm_diameter_14_5_mm_tall', '680_micro_farad', '16_volt'),
            ('8_mm_diameter_6_5_mm_tall', '220_micro_farad', '10_volt')):
            with self.subTest(size=size):
                base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'capacitor',
                        'taxonomy_3': size, 'taxonomy_4': 'electrolytic',
                        'taxonomy_5': value, 'taxonomy_6': voltage}
                part = dict(base)
                add_kicad_details(part)
                self.assertEqual(part['kicad']['symbol'], 'Device:C_Polarized')
                self.assertFalse(part['kicad']['machine_solder'] or part['kicad']['hand_solder'])
                self.assertIn('Schematic only', part['kicad_assembly_note'])
                identified = {**base, 'manufacturer': 'Manufacturer',
                              'part_number_manufacturer': 'Part'}
                add_kicad_details(identified)
                self.assertIn('kicad_review_blocked', identified)
                self.assertFalse(identified['kicad']['symbol'])

    def test_ti_interface_soic_accepts_default_silk(self):
        cases = [('sn75189adr', 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm')]
        cases += [(n, 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm') for n in
                  ('am26ls31cdr', 'am26ls32acdr', 'sn65lvds32dr', 'ds90lv032atmx_nopb')]
        for number, footprint in cases:
            for field in ('machine_solder', 'hand_solder'):
                with self.subTest(part=number, field=field):
                    base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                            'taxonomy_14': 'texas_instruments', 'taxonomy_15': number}
                    part = {**base, 'kicad': {field: footprint}}
                    add_kicad_details(part)
                    self.assertNotIn('kicad_review_blocked', part)
                    replacement = {**base, 'kicad': {field: 'Verified:replacement'}}
                    add_kicad_details(replacement)
                    self.assertNotIn('kicad_review_blocked', replacement)

    def test_rs232_soic16_accepts_default_silk(self):
        footprint = 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm'
        cases = [('analog_devices', 'adm202earnz_reel')]
        cases += [('stmicroelectronics', n) for n in
                  ('st202cdr', 'st202ecdr', 'st232cdr', 'st232ebdr')]
        for manufacturer, number in cases:
            for field in ('machine_solder', 'hand_solder'):
                with self.subTest(part=number, field=field):
                    base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                            'taxonomy_14': manufacturer, 'taxonomy_15': number}
                    part = {**base, 'kicad': {field: footprint}}
                    add_kicad_details(part)
                    self.assertNotIn('kicad_review_blocked', part)
                    replacement = {**base, 'kicad': {field: 'Verified:replacement'}}
                    add_kicad_details(replacement)
                    self.assertNotIn('kicad_review_blocked', replacement)

    def test_ti_new_package_accepts_default_silk(self):
        cases = [(n, 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm') for n in
                 ('sn75453bdr', 'sn75451bdr', 'tl7705bidr')]
        cases += [(n, 'Package_TO_SOT_SMD:SOT-23-5') for n in
                  ('tps76318dbvr', 'tps76333dbvr', 'tps79318dbvr',
                   'tps793285dbvr', 'tps79330dbvr')]
        for number, footprint in cases:
            for field in ('machine_solder', 'hand_solder'):
                with self.subTest(part=number, field=field):
                    base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                            'taxonomy_14': 'texas_instruments', 'taxonomy_15': number}
                    part = {**base, 'kicad': {field: footprint}}
                    add_kicad_details(part)
                    self.assertNotIn('kicad_review_blocked', part)
                    replacement = {**base, 'kicad': {field: 'Verified:replacement'}}
                    add_kicad_details(replacement)
                    self.assertNotIn('kicad_review_blocked', replacement)

    def test_xinglight1010_guard_is_specific_and_allows_replacement(self):
        cases = [('symbol', 'LED:WS2812B'),
                 ('machine_solder', 'LED_SMD:LED_SK6812_EC15_1.5x1.5mm'),
                 ('hand_solder', 'LED_SMD:LED_SK6812_EC15_1.5x1.5mm')]
        for field, master in cases:
            with self.subTest(field=field):
                base = {'taxonomy_1': 'electronic', 'taxonomy_2': 'led',
                        'taxonomy_6': 'xinglight', 'taxonomy_7': '1010rgbc'}
                part = {**base, 'kicad': {field: master}}
                add_kicad_details(part)
                self.assertIn('1010 drawing', part['kicad_review_blocked'])
                replacement = {**base, 'kicad': {field: 'Verified:replacement'}}
                add_kicad_details(replacement)
                self.assertNotIn('kicad_review_blocked', replacement)

    def test_sk6812side_land_guard_allows_reviewed_replacement(self):
        footprint = 'LED_SMD:LED_Xinglight_XL-4020RGBC-2812B_4x2mm_P0.85mm'
        for field in ('machine_solder', 'hand_solder'):
            with self.subTest(field=field):
                part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'led',
                        'taxonomy_6': 'opsco_optoelectronics',
                        'taxonomy_7': 'sk6812side_a', 'kicad': {field: footprint}}
                add_kicad_details(part)
                self.assertIn('recommended lands', part['kicad_review_blocked'])
                replacement = {'taxonomy_1': 'electronic', 'taxonomy_2': 'led',
                               'taxonomy_6': 'opsco_optoelectronics',
                               'taxonomy_7': 'sk6812side_a',
                               'kicad': {field: 'Verified:replacement'}}
                add_kicad_details(replacement)
                self.assertNotIn('kicad_review_blocked', replacement)

    def test_sk6812minie_land_guard_allows_reviewed_replacement(self):
        footprint = 'LED_SMD:LED_SK6812MINI-E_3.2x2.8mm_P1.5mm_ReverseMount'
        for field in ('machine_solder', 'hand_solder'):
            with self.subTest(field=field):
                part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'led',
                        'taxonomy_6': 'opsco_optoelectronics',
                        'taxonomy_7': 'sk6812mini_e', 'kicad': {field: footprint}}
                add_kicad_details(part)
                self.assertIn('land dimensions', part['kicad_review_blocked'])
                replacement = {'taxonomy_1': 'electronic', 'taxonomy_2': 'led',
                               'taxonomy_6': 'opsco_optoelectronics',
                               'taxonomy_7': 'sk6812mini_e',
                               'kicad': {field: 'Verified:replacement'}}
                add_kicad_details(replacement)
                self.assertNotIn('kicad_review_blocked', replacement)

    def test_package_clearance_guards(self):
        tssop48 = 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'
        jcet = 'jiangsu_changjing_electronics_technology_co_ltd'
        cases = [('nexperia', number, tssop48) for number in (
            '74lvc16244adgg_118', '74alvc164245dgg_11',
            '74lvc162245adgg_11', '74lvc16374adgg_118')]
        cases += [
            ('nexperia', '74lvc4245apw_118', 'Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm'),
            (jcet, 'cj78l05', 'Package_TO_SOT_SMD:SOT-89-3'),
            (jcet, 'cj78l05', 'Package_TO_SOT_SMD:SOT-89-3_Handsoldering'),
            (jcet, 'cj431_ta', 'Package_TO_SOT_THT:TO-92_Inline'),
            ('bourns', 'tc33x_2_103e', 'Potentiometer_SMD:Potentiometer_Bourns_TC33X_Vertical'),
            ('bourns', 'tc33x_2_105e', 'Potentiometer_SMD:Potentiometer_Bourns_TC33X_Vertical'),
            ('analog_devices', 'adxl345', 'Package_LGA:LGA-14_3x5mm_P0.8mm_LayoutBorder1x6y'),
            ('bosch', 'bmp388', 'Package_LGA:ST_HLGA-10_2x2mm_P0.5mm_LayoutBorder3x2y'),
            ('bosch', 'bmp388', 'Package_LGA:Rohm_MLGA010V020A_LGA-10_2x2mm_P0.45mm_LayoutBorder2x3y'),
            ('broadcom', 'apds_9960', 'Sensor:Avago_APDS-9960'),
            ('vishay', 'tcrt5000l', 'OptoDevice:Vishay_TCRT5000'),
            ('everlight', 'pt204_6b', 'LED_THT:LED_D3.0mm'),
            ('everlight', 'pt333_3b', 'LED_THT:LED_D5.0mm'),
        ]
        for maker, number, footprint in cases:
            for field in ('machine_solder', 'hand_solder'):
                with self.subTest(part=number, footprint=footprint, field=field):
                    part = {'taxonomy_1': 'electronic',
                            'taxonomy_2': ('potentiometer' if maker == 'bourns' else
                                           'sensor' if maker in ('analog_devices', 'bosch') else 'ic'),
                            'taxonomy_14': maker, 'taxonomy_15': number,
                            'kicad': {field: footprint}}
                    add_kicad_details(part)
                    if number == 'cj78l05':
                        # Only the symbol was approved. A footprint by itself cannot establish tab wiring.
                        self.assertIn('tab connection', part['kicad_review_blocked'])
                        self.assertIs(part['kicad']['allow_project_fallback'], False)
                        continue
                    if maker in ('nexperia', 'bourns', 'broadcom'):
                        self.assertNotIn('kicad_review_blocked', part)
                        continue
                    self.assertIn('clearance', part['kicad_review_blocked'])
                    part['kicad'].update({field: 'Verified:replacement'})
                    part.pop('kicad_review_blocked')
                    add_kicad_details(part)
                    self.assertNotIn('kicad_review_blocked', part)

    def test_toshiba_sc70_and_sg3525_electrical_guards(self):
        cases = (
            ('toshiba', 'tc7s14fu_lf', 'machine_solder',
             'Package_TO_SOT_SMD:SOT-353_SC-70-5', None),
            ('toshiba', 'tc7s14fu_lf', 'hand_solder',
             'Package_TO_SOT_SMD:SOT-353_SC-70-5', None),
            ('onsemi', 'sg3525ang', 'symbol', 'Regulator_Controller:SG3525',
             'reference output'),
            ('st', 'lsm9ds1tr', 'symbol', 'Sensor_Motion:LSM9DS1',
             'I2C addresses'),
        )
        for maker, number, field, master, issue in cases:
            with self.subTest(part=number, field=field):
                part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                        'taxonomy_14': maker, 'taxonomy_15': number,
                        'kicad': {field: master}}
                add_kicad_details(part)
                if issue:
                    self.assertIn(issue, part['kicad_review_blocked'])
                else:
                    self.assertNotIn('kicad_review_blocked', part)
                replacement = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                               'taxonomy_14': maker, 'taxonomy_15': number,
                               'kicad': {field: 'Verified:replacement'}}
                add_kicad_details(replacement)
                self.assertNotIn('kicad_review_blocked', replacement)

    def test_interface_and_toshiba_package_accepts_default_silk(self):
        cases = (
            ('texas_instruments', 'sn75176bdr', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'),
            ('texas_instruments', 'sn65hvd3082edr', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'),
            ('nxp_semiconductors', 'tja1040t_cm_118', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'),
            ('nxp_semiconductors', 'tja1050t_cm_118', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'),
            ('nxp_semiconductors', 'tja1020t_cm_118', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'),
            ('toshiba', 'tc7su04f_lf', 'Package_TO_SOT_SMD:SOT-23-5'),
            ('toshiba', 'tc7s32f', 'Package_TO_SOT_SMD:SOT-23-5'),
        )
        for maker, number, footprint in cases:
            for field in ('machine_solder', 'hand_solder'):
                with self.subTest(part=number, field=field):
                    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                            'taxonomy_14': maker, 'taxonomy_15': number,
                            'kicad': {field: footprint}}
                    add_kicad_details(part)
                    self.assertNotIn('kicad_review_blocked', part)
            part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                    'taxonomy_14': maker, 'taxonomy_15': number,
                    'kicad': {'machine_solder': 'Verified:replacement'}}
            add_kicad_details(part)
            self.assertNotIn('kicad_review_blocked', part)

    def test_bpw34fs_regeneration_preserves_body_and_polarity(self):
        key = ('electronic_photodiode_surface_mount_3_7_x_4_5_mm_'
               'osram_opto_semiconductors_bpw34fs')
        options = {populate.build_oomp_id(p): p for p in populate.legacy_options()}
        part = options[key]
        details.main(extras=[part])
        add_kicad_details(part)
        self.assertEqual(part['dimensions_mm'], {'length': 4.5, 'width': 4.0, 'height': 1.2})
        self.assertEqual(part['kicad']['symbol'], 'Device:D_Photo')
        self.assertEqual(part['kicad']['machine_solder'], 'OptoDevice:Osram_BPW34S-SMD')
        self.assertFalse(part['kicad']['allow_project_fallback'])

    def test_sp3485_accepts_default_silk(self):
        part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                'taxonomy_14': 'maxlinear', 'taxonomy_15': 'sp3485en_l_tr',
                'kicad': {'machine_solder': 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'}}
        add_kicad_details(part)
        self.assertNotIn('kicad_review_blocked', part)

    def test_other_soic8_accepts_default_silk(self):
        parts = {
            'infineon': ('ir2101strpbf', 'ir2103strpbf', 'ir2104strpbf',
                         'ir2108strpbf', 'ir2109strpbf', 'ir2111spbf',
                         'ir2184strpbf', 'irs2103strpbf', 'ir21531strpbf',
                         'irs2153dstrpbf'),
            'microchip': ('at24c16c_sshm_t', '24lc256t_i_sn', 'at24c256c_sshl_t',
                          'at24c02c_sshm_t', 'at24c04c_sshm_t', '24lc64t_i_sn',
                          'at24c64d_sshm_t', '24lc08bt_i_sn', 'at93c86a_10su_2_7t',
                          'at25160b_sshl_t', 'at24c128c_sshm_t', '24lc16bt_i_sn',
                          '24lc01bt_i_sn', '24lc02bt_i_sn', 'at93c46dn_sh_t',
                          '93lc56bt_i_sn', '25lc640t_i_sn', 'tc7660eoa713'),
            'onsemi': ('uc2842bd1r2g', 'uc3842bd1r2g', 'uc3844bd1r2g'),
            'stmicroelectronics': ('uc3845bd1013tr', 'tl062cdt', 'ts912bidt',
                                  'tjm4558cdt', 'tl081cdt', 'ua741cdt', 'ts393idt'),
        }
        bad = 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'
        for maker, numbers in parts.items():
            for number in numbers:
                for field in ('machine_solder', 'hand_solder'):
                    with self.subTest(maker=maker, number=number, field=field):
                        part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                                'taxonomy_14': maker, 'taxonomy_15': number,
                                'kicad': {field: bad}}
                        add_kicad_details(part)
                        self.assertNotIn('kicad_review_blocked', part)
                replacement = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
                               'taxonomy_14': maker, 'taxonomy_15': number,
                               'kicad': {'machine_solder': 'Verified:replacement'}}
                add_kicad_details(replacement)
                self.assertNotIn('kicad_review_blocked', replacement)

    def test_ti_d0008a_accepts_default_silk(self):
        options = {populate.build_oomp_id(p): p for p in populate.legacy_options()}
        suffixes = ('ne555dr', 'tlc555cd', 'tlc27m2cdr', 'tl072idr', 'tl082idr',
                    'tl062idr', 'tlc27l2cdr', 'tlc2272cdr', 'lm358dr', 'ucc2802dtr',
                    'ucc38c40dr', 'sa555dr', 'tlc555cdr', 'tlc555idr')
        records = [part for key, part in options.items()
                   if any(key.endswith('_texas_instruments_' + suffix) for suffix in suffixes)]
        self.assertEqual(len(records), len(suffixes))
        details.main(extras=records)
        for part in records:
            with self.subTest(part=populate.build_oomp_id(part)):
                add_kicad_details(part)
                self.assertNotIn('kicad_review_blocked', part)

    def test_regeneration_preserves_reviewed_selections(self):
        selections = reviewed_masters()
        options = {populate.build_oomp_id(p): p for p in populate.legacy_options()}
        records = {key: options[key] for key in selections if key in options}
        details.main(extras=list(records.values()))
        # Match population order. Definition-backed records already contain
        # their details and must still pass every selection assertion below.
        for key in selections.keys() - records.keys():
            part, = populate.load_definitions(options.values(), key)
            self.assertEqual(populate.build_oomp_id(part.copy()), key)
            records[key] = part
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

    def test_stock_dip_geometry_for_reviewed_ics(self):
        from kicad_agents import cad_review, kicad_library_agent as cad, reviewed_tht
        masters = cad.Masters()
        records = {}
        for key, row in reviewed_masters().items():
            if key.startswith('electronic_ic_') and row['machine_solder'].startswith('Package_DIP:DIP-'):
                source = cad_review.load_yaml(cad.ROOT / 'parts_source' / key / 'working.yaml')
                records[key] = {field: source.get(field) for field in (
                    'manufacturer', 'part_number_manufacturer', 'part_number_lcsc', 'part_number_jlcpcb')}
        apply_reviewed_masters(records)
        self.assertTrue(records)
        for key, part in records.items():
            with self.subTest(key=key):
                self.assertNotIn('kicad_land_pattern', part)
                with self.assertRaisesRegex(ValueError, 'stock KiCad DIP'):
                    reviewed_tht.check_stock_dip(dict(taxonomy_2='ic', kicad_land_pattern='old'), part['kicad'])
                output = cad.ROOT / 'parts' / key / 'data/kicad'
                for kind in ('machine_solder', 'hand_solder'):
                    name = part['kicad'].get(kind)
                    if not name:
                        continue
                    master = cad.sx.parse(masters.footprint_path(name).read_text(encoding='utf8'))
                    fp = cad.sx.parse((output / kind / (key + '.kicad_mod')).read_text(encoding='utf8'))
                    for feature in ('pad', 'fp_rect', 'fp_line', 'fp_arc'):
                        self.assertEqual(cad.sx.children(fp, feature), cad.sx.children(master, feature))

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
        from pathlib import Path
        from kicad_agents.kicad_library_agent import ROOT, sx

        for key, row in reviewed_masters().items():
            if not key.endswith("_sn74cbtd3384pwr"):
                continue
            # The KiCad master has tri-state terminals. The reviewed asset
            # applies explicit passive overrides, so inspect the emitted symbol.
            path = Path(ROOT) / 'parts' / key / 'data' / 'kicad' / f'{key}.kicad_sym'
            library = sx.parse(path.read_text(encoding='utf8'))
            master, = sx.children(library, 'symbol')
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

