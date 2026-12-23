"""Apply exact, reviewed legacy selections. The work queue is not a build input."""

import csv
from functools import lru_cache
from pathlib import Path

from kicad_agents import reviewed_tht


R3000_DO41 = 'electronic_diode_rectifier_do_41_mdd_microdiode_semiconductor_r3000'
SP3232_NS = 'electronic_ic_interface_rs_232_transceiver_soic_16_maxlinear_sp3232eben_l_tr'
TI_DL48 = {
    'electronic_ic_logic_16_bit_bus_buffer_tri_state_ssop_48_300mil_texas_instruments_sn74abt162244dlrg4': ('SN74ABT162244DLRG4', 'C6916', 'ti_sn74x162244'),
    'electronic_ic_logic_16_bit_bus_transceiver_tri_state_ssop_48_300mil_texas_instruments_sn74lvth16245adlr': ('SN74LVTH16245ADLR', 'C7048', 'ti_sn74lvch16245a'),
}


def verify_ordered_masters(key, part, selection):
    """Keep variant-specific selections tied to the reviewed supplier order."""
    if key in TI_DL48:
        order, code, variant = TI_DL48[key]
        expected = ('74xx:MC74LCX16245DT', 'Package_SO:SSOP-48_7.5x15.9mm_P0.635mm', '')
        if (part.get('kicad_symbol_variant') != variant
                or part.get('kicad_land_pattern') != 'ti_dl48_courtyard'):
            raise ValueError(f'{key}: incorrect DL48 symbol or land transformation')
    elif key == R3000_DO41:
        order, code = 'R3000', 'C2485'
        footprint = 'Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal'
        expected = ('Device:D', footprint, footprint)
    elif key == SP3232_NS:
        order, code = 'SP3232EBEN-L/TR', 'C6852'
        expected = ('Interface_UART:MAX3232', 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm', '')
    else:
        return
    if (part.get('part_number_manufacturer') != order or part.get('part_number_lcsc') != code
            or tuple(selection.get(f, '') for f in ('symbol', 'machine_solder', 'hand_solder')) != expected
            or selection.get('allow_project_fallback') is not False):
        raise ValueError(f'{key}: expected reviewed order {order}, {code} and matching masters')


NXP_SOT96_TRANSCEIVERS = {
    'electronic_ic_interface_lin_transceiver_soic_8_nxp_semiconductors_tja1020t_cm_118': 'TJA1020T/CM,118',
    'electronic_ic_interface_can_transceiver_soic_8_nxp_semiconductors_tja1040t_cm_118': 'TJA1040T/CM,118',
    'electronic_ic_interface_can_transceiver_soic_8_nxp_semiconductors_tja1050t_cm_118': 'TJA1050T/CM,118',
}


# Standard lands with explicit assumptions from the December retry.
STANDARD_LAND_NOTES = {
    'electronic_diode_rectifier_sma_m4',
    'electronic_diode_schottky_sod_123_jiangsu_changjing_electronics_technology_co_ltd_b0530w',
    'electronic_diode_switching_sod_123_jiangsu_changjing_electronics_technology_co_ltd_1n4148w',
    'electronic_diode_switching_sod_123_onsemi_1n4148w',
    'electronic_diode_zener_sod_123_jiangsu_changjing_electronics_technology_co_ltd_mmsz5235b',
    'electronic_diode_zener_sod_123_jiangsu_changjing_electronics_technology_co_ltd_mmsz5238b',
    'electronic_diode_zener_sod_123_jiangsu_changjing_electronics_technology_co_ltd_mmsz5245b',
    'electronic_diode_zener_sod_123_jiangsu_changjing_electronics_technology_co_ltd_mmsz5248b',
    'electronic_inductor_0603_30_ohm',
    'electronic_inductor_0603_33_nano_henry',
    'electronic_inductor_0603_470_ohm',
}


# Keep electrical exceptions scoped to the actual reviewed IC, symbol and package.
DIP_REVIEWS = {
    'electronic_ic_driver_dual_peripheral_and_gate_driver_dip_8_texas_instruments_sn75451bp':
        ('74xx:74LS09', 'Package_DIP:DIP-8_W7.62mm', 'kicad_driver_review_verified'),
    'electronic_ic_interface_rs485_rs422_transceiver_dip_8_texas_instruments_sn75176bp':
        ('OOMP_Custom:electronic_ic_interface_rs485_rs422_transceiver_dip_8_texas_instruments_sn75176bp', 'Package_DIP:DIP-8_W7.62mm', 'kicad_interface_review_verified'),
    'electronic_ic_microcontroller_8_bit_8051_dip_20_microchip_at89c2051_24pu':
        ('MCU_Microchip_8051:AT89C2051-24P', 'Package_DIP:DIP-20_W7.62mm', 'kicad_at89c2051_dip_review_verified'),
    'electronic_ic_pld_eepld_16v8b_dip_20_microchip_atf16v8b_15pu':
        ('Logic_Programmable:ATF16V8Bxx-xxPU', 'Package_DIP:DIP-20_W7.62mm', 'kicad_clock_pld_review_verified'),
    'electronic_ic_power_management_offline_switching_converter_dip_8_stmicroelectronics_viper12adipe':
        ('Regulator_Switching:VIPer22ADIP-E', 'Package_DIP:DIP-8_W7.62mm', 'kicad_viper_dip_review_verified'),
    'electronic_ic_power_management_offline_switching_converter_dip_8_stmicroelectronics_viper22adipe':
        ('Regulator_Switching:VIPer22ADIP-E', 'Package_DIP:DIP-8_W7.62mm', 'kicad_viper_dip_review_verified'),
}


@lru_cache(maxsize=1)
def reviewed_masters():
    path = Path(__file__).with_name("config") / "kicad_reviewed_masters.csv"
    result = {}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            key = row["id"]
            if not key or key in result or not row["symbol"] or not row["machine_solder"]:
                raise ValueError(f"Missing or duplicate reviewed KiCad selection for {key}")
            result[key] = row
    return result


def apply_reviewed_masters(extras):
    selections = reviewed_masters()
    for key in extras.keys() & selections.keys():
        part = extras[key]
        row = selections[key]
        cad = part.setdefault("kicad", {})
        for field in ("symbol", "machine_solder", "hand_solder"):
            if cad.get(field) and cad[field] != row[field]:
                raise ValueError(f"{key}: conflicting {field} master")
            cad[field] = row[field]
        cad["allow_project_fallback"] = False
        if key == 'electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_16_pin_jst_bm16b_srss_tb':
            if (row['symbol'] != 'Connector_Generic:Conn_01x16' or row['machine_solder'] != 'OOMP_Custom:' + key
                    or row['hand_solder']):
                raise ValueError(f'{key}: unexpected BM16B selection')
            part['kicad_jst_bm16b_review_verified'] = True
            part['kicad_assembly_note'] = row['description']
            part['kicad_no_auto_hand_solder'] = True
        if key == 'electronic_sensor_gnss_module_quectel_l86_m33':
            if (row['symbol'] != 'OOMP_Custom:' + key or row['machine_solder'] != 'OOMP_Custom:' + key
                    or row['hand_solder']):
                raise ValueError(f'{key}: unexpected L86 selection')
            part['kicad_gnss_review_verified'] = True
            part['kicad_assembly_note'] = row['description']
            part['kicad_no_auto_hand_solder'] = True
        if key == 'electronic_sensor_pressure_temperature_lga_10_bosch_bmp388':
            if (row['symbol'] != 'OOMP_Custom:' + key or row['machine_solder'] != 'OOMP_Custom:' + key
                    or row['hand_solder']):
                raise ValueError(f'{key}: unexpected BMP388 selection')
            part['kicad_assembly_note'] = row['description']
            part['kicad_no_auto_hand_solder'] = True
        if key == 'electronic_sensor_accelerometer_lga_14_analog_devices_adxl345':
            if (row['symbol'] != 'OOMP_Custom:' + key or row['machine_solder'] != 'OOMP_Custom:' + key
                    or row['hand_solder']):
                raise ValueError(f'{key}: unexpected CC-14-1 selection')
            part['kicad_assembly_note'] = row['description']
            part['kicad_no_auto_hand_solder'] = True
        if key == 'electronic_ic_power_management_buck_converter_vssop_10_texas_instruments_tps62000dgsr':
            if (row['symbol'] != 'OOMP_Custom:' + key or row['machine_solder'] != 'OOMP_Custom:' + key
                    or row['hand_solder']):
                raise ValueError(f'{key}: unexpected DGS0010A selection')
            part['kicad_ti_power_review_verified'] = True
            part['kicad_assembly_note'] = row['description']
            part['kicad_no_auto_hand_solder'] = True
        if key == 'electronic_ic_power_management_battery_charger_ic_qfn_20_ep_texas_instruments_bq24070rhlr':
            if (row['symbol'] != 'OOMP_Custom:' + key or row['hand_solder']
                    or row['machine_solder'] != 'Package_DFN_QFN:Texas_VQFN-RHL-20'):
                raise ValueError(f'{key}: unexpected RHL0020A selection')
            part['kicad_ti_power_review_verified'] = True
            part['kicad_assembly_note'] = row['description']
            part['kicad_no_auto_hand_solder'] = True
        if key in TI_DL48 or key in (R3000_DO41, SP3232_NS):
            part['kicad_assembly_note'] = row['description']
            if key in TI_DL48:
                part['kicad_symbol_variant'] = TI_DL48[key][2]
                part['kicad_land_pattern'] = 'ti_dl48_courtyard'
                part['kicad_logic_48_review_verified'] = True
                part['kicad_no_auto_hand_solder'] = True
            if key == SP3232_NS:
                part['kicad_rs232_review_verified'] = True
                part['kicad_no_auto_hand_solder'] = True
        if key in NXP_SOT96_TRANSCEIVERS:
            if (row['symbol'] != 'OOMP_Custom:' + key or row['hand_solder']
                    or row['machine_solder'] != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
                raise ValueError(f'{key}: unexpected SOT96-1 selection')
            part['kicad_land_pattern'] = 'nxp_sot96_1_courtyard'
            part['kicad_assembly_note'] = row['description']
        if key == 'electronic_ic_memory_microwire_eeprom_16_kbit_soic_8_microchip_at93c86a_10su_2_7t':
            if (row['symbol'] != 'Memory_EEPROM:93CxxC' or row['hand_solder']
                    or row['machine_solder'] != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
                raise ValueError(f'{key}: unexpected AT93C86A selection')
            part['kicad_land_pattern'] = 'microchip_at93c86a_sn'
            part['kicad_assembly_note'] = row['description']
        if key in STANDARD_LAND_NOTES:
            part['kicad_assembly_note'] = row['description']
        layout = reviewed_tht.spec(key)
        if layout:
            pattern, count, master = layout
            if row['machine_solder'] != master or row['hand_solder'] != master:
                raise ValueError(f'{key}: reviewed THT master changed')
            if pattern not in ('ti_n14', 'on_dip6'):
                part['kicad_land_pattern'] = pattern
                part['kicad_assembly_note'] = reviewed_tht.EVIDENCE[pattern]
            if pattern.startswith(('header_', '4ucon_')) or pattern == 'dilb_socket':
                reviewed_tht.connector_details(part, key, pattern, count, row['datasheet'])
        if key in DIP_REVIEWS:
            symbol, package, flag = DIP_REVIEWS[key]
            if row['symbol'] != symbol or row['machine_solder'] != package or row['hand_solder'] != package:
                raise ValueError(f'{key}: unexpected reviewed DIP selection')
            part[flag] = True
            if flag == 'kicad_driver_review_verified':
                part['kicad_symbol_variant'] = 'ti_sn75451b'
        if (row['machine_solder'].startswith('Package_DIP:DIP-') and
                (key in DIP_REVIEWS or (layout and layout[0] in ('ti_n14', 'on_dip6')) or
                 key.endswith(('_ir2110pbf', '_ir2112pbf', '_ir2113pbf', '_ir2520dpbf',
                               '_ir2101pbf', '_ir2153pbf', '_tl494cn', '_sg3525ang', '_6n139m')))):
            part['kicad_assembly_note'] = (
                'Stock KiCad DIP geometry. The body can extend beyond the courtyard. Check lead fit '
                'in 0.80 mm finished holes, placement clearance and application isolation before fabrication. '
                + row['description'])
        variant = reviewed_tht.symbol_variant(key)
        if variant:
            part['kicad_symbol_variant'] = variant
        if row['machine_solder'] == reviewed_tht.TO220 and '_to_220_' in key:
            part['kicad_assembly_note'] = (
                'Owner-selected stock KiCad TO-220-3 vertical, 1.10 mm drill. '
                'Maximum lead diagonals reach 1.124 mm. Verify actual leads and finished holes before fabrication. '
                + row['description'])
        if row['machine_solder'] == reviewed_tht.SOT and row['hand_solder'].endswith('_HandSoldering'):
            part['kicad_assembly_note'] = (
                'Owner-selected KiCad SOT-23-5 defaults. Verify body protrusions and assembly clearances '
                'for the supplied revision. ' + row['description'])
            if key.endswith('_richtek_rt9080_33'):
                part['kicad_sot_regulator_review_verified'] = True
            if key.endswith('_diodes_ap2112k_3_3'):
                part['kicad_ap2112_review_verified'] = True
        if (key == "electronic_diode_rectifier_sod_123fl_mdd_microdiode_semiconductor_sm4007pl"
                and row["symbol"] == "Device:D"
                and row["machine_solder"] == "Diode_SMD:D_SOD-123F"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "mdd_sm4007pl_sod123fl"
            part["kicad_no_auto_hand_solder"] = True
            if isinstance(part.get("jlcpcb_selection"), dict):
                part["jlcpcb_selection"]["footprint_checked"] = True
                part["jlcpcb_selection"]["pinout_checked"] = True
                part["jlcpcb_selection"]["visual_review"] = "MDD rev 2025A4 pp. 1, 3: polarity, package envelope and suggested lands reviewed; footprint uses the manufacturer reference lands."
                part["jlcpcb_selection"]["compatibility_notes"] = "Exact MDD SM4007PL, SOD-123FL, 1 A and 1 kV. Symbol and manufacturer reference land pattern reviewed; pin numbers follow the KiCad cathode/anode convention."
        if (key == "electronic_diode_schottky_sod_323_guangdong_hottech_1n5819ws"
                and row["symbol"] == "Diode:1N5819WS"
                and row["machine_solder"] == row["hand_solder"] == "Diode_SMD:D_SOD-323"):
            part["kicad_land_pattern"] = "hottech_1n5819ws_sod323"
        if (key == "electronic_ic_interface_rs_232_transceiver_ssop_20_208mil_maxlinear_sp3223eea_l_tr"
                and row["symbol"] == "74xx:74HC595"
                and row["machine_solder"] == "Package_SO:SSOP-20_5.3x7.2mm_P0.65mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "exar_sp3223"
            part["kicad_land_pattern"] = "exar_ssop20_recommended_lands"
            part["kicad_rs232_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_interface_rs_232_transceiver_ssop_28_208mil_analog_devices_adm213earsz_reel"
                and row["symbol"] == "74xx:74HC595"
                and row["machine_solder"] == "Package_SO:SSOP-28_5.3x10.2mm_P0.65mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "adi_adm213"
            part["kicad_land_pattern"] = "adi_rs28_compatible_lands"
            part["kicad_adm213_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_interface_can_controller_soic_28_nxp_semiconductors_sja1000t_n1_118"
                and row["symbol"] == "74xx:74HC595"
                and row["machine_solder"] == "Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "nxp_sja1000"
            part["kicad_land_pattern"] = "nxp_sot136_courtyard"
            part["kicad_interface_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711"
                and row["symbol"] == "Analog_ADC:HX711"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "avia_hx711_so16_courtyard"
            part["kicad_hx711_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_clock_management_zero_delay_clock_buffer_soic_16_infineon_cypress_semicon_cy2308sxi_1"
                and row["symbol"] == "74xx:74HC595"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "cypress_cy2308"
            part["kicad_land_pattern"] = "cypress_cy2308_courtyard"
            part["kicad_clock_pld_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_optocoupler_phototransistor_output_sop_4_175mil_lite_on_ltv_217_b_g"
                and row["symbol"] == "Isolator:PC817"
                and row["machine_solder"] == "Package_SO:SOP-4_4.4x2.6mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "liteon_ltv217"
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_optocoupler_phototransistor_output_smd_4p_lite_on_ltv_817s_ta1_c"
                and row["symbol"] == "Isolator:PC817"
                and row["machine_solder"] == "Package_DIP:SMDIP-4_W9.53mm_Clearance8mm"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "liteon_ltv817s"
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_vishay_intertech_sfh6106_1x001t"
                and row["symbol"] == "Isolator:PC817"
                and row["machine_solder"] == "Package_DIP:SMDIP-4_W9.53mm_Clearance8mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "vishay_sfh6106"
            part["kicad_land_pattern"] = "vishay_sfh6106"
            part["kicad_no_auto_hand_solder"] = True
        toshiba_mfsop = {
            "electronic_ic_optocoupler_photodarlington_output_optocoupler_sop_4_toshiba_tlp127_tpl_u_f": "Isolator:TLP127",
            "electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_toshiba_tlp124_bv_tpl_f": "Isolator:TLP185",
        }
        if (key in toshiba_mfsop and row["symbol"] == toshiba_mfsop[key]
                and row["machine_solder"] == "Package_SO:Toshiba_SOIC-4-6_4.4x3.6mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "toshiba_mfsop6_courtyard"
            part["kicad_no_auto_hand_solder"] = True
        broadcom_opto = {
            "electronic_ic_optocoupler_phototransistor_output_optocoupler_soic_8_broadcom_limited_hcpl_0501_500e": "Isolator:6N135",
            "electronic_ic_optocoupler_phototransistor_output_optocoupler_soic_8_broadcom_limited_hcpl_0600_500e": "Isolator:HCPL-0600",
        }
        if (key in broadcom_opto and row["symbol"] == broadcom_opto[key]
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
                and row["hand_solder"] == row["machine_solder"]):
            part["kicad_symbol_variant"] = "broadcom_hcpl_so8"
            part["kicad_land_pattern"] = "broadcom_hcpl_so8"
        if (key == "electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_onsemi_fod817as"
                and row["symbol"] == "Isolator:PC817"
                and row["machine_solder"] == "Package_DIP:SMDIP-4_W9.53mm_Clearance8mm"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "fairchild_fod817_smd"
            part["kicad_no_auto_hand_solder"] = True
        st_rs232 = {
            "electronic_ic_interface_rs_232_transceiver_soic_16_stmicroelectronics_st202cdr": "Interface_UART:MAX202",
            "electronic_ic_interface_rs_232_transceiver_soic_16_stmicroelectronics_st202ecdr": "Interface_UART:MAX202",
            "electronic_ic_interface_rs_232_transceiver_soic_16_stmicroelectronics_st232cdr": "Interface_UART:MAX232",
            "electronic_ic_interface_rs_232_transceiver_soic_16_stmicroelectronics_st232ebdr": "Interface_UART:MAX232",
        }
        if (key in st_rs232 and row["symbol"] == st_rs232[key]
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "st_so16_max_body_courtyard"
        if (key == "electronic_ic_interface_rs_232_transceiver_soic_16_analog_devices_adm202earnz_reel"
                and row["symbol"] == "Interface_UART:MAX202"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "adi_r16_max_body_courtyard"
        if (key == "electronic_ic_logic_dual_retriggerable_monostable_multivibrator_soic_16_onsemi_74vhc123amx"
                and row["symbol"] == "74xx:74HC123"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "onsemi_751bg_max_body_courtyard"
            part["kicad_pin_electrical_types"] = {n: "passive" for n in ("6", "7", "14", "15")}
        if (key == "electronic_ic_power_management_buck_converter_soic_8_xlsemi_xl1509_5_0e1"
                and row["symbol"] == "Regulator_Switching:XL1509-5.0"
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "xlsemi_xl1509_so8_courtyard"
            part["kicad_power_review_verified"] = True
        if (key == "electronic_ic_power_management_adjustable_shunt_voltage_reference_to_92_3_texas_instruments_tl431aclp"
                and row["symbol"] == "Reference_Voltage:TL432PK"
                and row["machine_solder"] == "Package_TO_SOT_THT:TO-92_Inline"):
            part["kicad_land_pattern"] = "ti_lp0003a_straight"
            part["kicad_tl431aclp_review_verified"] = True
        # This part has an independent source guard. Only the exact reviewed
        # combination can satisfy it; removing or changing the registry row
        # must reinstate the guard on the next population.
        if (key in {"electronic_potentiometer_trimmer_through_hole_10_kilo_ohm_bourns_tc33x_2_103e",
                    "electronic_potentiometer_trimmer_through_hole_1_mega_ohm_bourns_tc33x_2_105e"}
                and row["symbol"] == "Device:R_Potentiometer_Trim"
                and row["machine_solder"] == "Potentiometer_SMD:Potentiometer_Bourns_TC33X_Vertical"):
            part["kicad_land_pattern"] = "bourns_tc33x_max_courtyard"
        if (key == "electronic_ic_logic_quad_bilateral_analog_switch_soic_14_texas_instruments_cd4016bm96"
                and row["symbol"] == "4xxx:4016"
                and row["machine_solder"] == "Package_SO:SOIC-14_3.9x8.7mm_P1.27mm"):
            part["kicad_cd4016bm96_review_verified"] = True
        if (key == "electronic_ic_logic_quad_2_input_xnor_gate_open_drain_soic_14_texas_instruments_sn74hc266dr"
                and row["symbol"] == "74xx_IEEE:74LS266"):
            # The official graphical master has the correct gates and pinout,
            # but its output electrical types omit the open-drain behavior.
            part["kicad_pin_electrical_types"] = {
                number: "open_collector" for number in ("3", "4", "10", "11")
            }
        if (key == "electronic_ic_power_management_pwm_controller_soic_16_texas_instruments_tl594cdr"
                and row["symbol"] == "Regulator_Controller:TL494"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"):
            # TI TL594 SLVS052J table 4-1 classifies FEEDBACK as an input.
            part["kicad_pin_electrical_types"] = {"3": "input"}
            part["kicad_tl594cdr_review_verified"] = True
        if (key == "electronic_ic_logic_16_channel_analog_multiplexer_soic_24_300mil_texas_instruments_cd4067bm96"
                and row["symbol"] == "Analog_Switch:HEF4067BT"
                and row["machine_solder"] == "Package_SO:SOIC-24W_7.5x15.4mm_P1.27mm"):
            part["kicad_land_pattern"] = "ti_dw24_max_body_courtyard"
            part["kicad_cd4067_review_verified"] = True
        if (key == "electronic_ic_logic_4_to_16_line_decoder_demultiplexer_latched_soic_24_300mil_texas_instruments_cd74hc4514m96"
                and row["symbol"] == "4xxx_IEEE:4514"
                and row["machine_solder"] == "Package_SO:SOIC-24W_7.5x15.4mm_P1.27mm"):
            part["kicad_land_pattern"] = "ti_dw24_max_body_courtyard"
            part["kicad_remaining_logic_verified"] = True
        if (key == "electronic_ic_logic_octal_fet_bus_switch_soic_20_300mil_texas_instruments_sn74cbt3244dwr"
                and row["symbol"] == "74xx:74CBTLV3861"
                and row["machine_solder"] == "Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm"):
            part["kicad_symbol_variant"] = "ti_sn74cbt3244_two_enable"
            part["kicad_land_pattern"] = "ti_dw20_max_body_courtyard"
            part["kicad_ti_bus_switch_verified"] = True
        if (key == "electronic_ic_logic_octal_fet_bus_switch_tssop_20_texas_instruments_sn74cbtlv3245apwr"
                and row["symbol"] == "74xx:74CBTLV3861"
                and row["machine_solder"] == "Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "ti_sn74cbtlv3245a_single_enable"
            part["kicad_land_pattern"] = "ti_pw20_example_lands"
            part["kicad_ti_bus_switch_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_logic_quad_2_channel_fet_multiplexer_ssop_16_4_4mm_texas_instruments_sn74cb3q3257dbqr"
                and row["symbol"] == "74xx:74CBTLV3257"
                and row["machine_solder"] == "Package_SO:SSOP-16_3.9x4.9mm_P0.635mm"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "ti_dbq16_courtyard"
            part["kicad_symbol_variant"] = "ti_cb3q3257_fields"
            part["kicad_ti_bus_switch_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_24_texas_instruments_sn74lvcc4245apwr"
                and row["symbol"] == "74xx:74HC245"
                and row["machine_solder"] == "Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "ti_sn74lvcc4245a_dual_supply"
            part["kicad_land_pattern"] = "ti_pw24_example_lands"
            part["kicad_remaining_logic_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_24_nexperia_74lvc4245apw_118"
                and row["symbol"] == "74xx:74HC245"
                and row["machine_solder"] == "Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "nexperia_74lvc4245a_dual_supply"
            part["kicad_land_pattern"] = "ti_pw24_example_lands"
            part["kicad_remaining_logic_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_logic_power_logic_octal_shift_register_driver_soic_20_300mil_texas_instruments_tpic6b595dwr"
                and row["symbol"] == "74xx:74HC595"
                and row["machine_solder"] == "Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm"):
            part["kicad_symbol_variant"] = "ti_tpic6b595_open_drain"
            part["kicad_land_pattern"] = "ti_dw20_max_body_courtyard"
            part["kicad_remaining_logic_verified"] = True
        if (key == "electronic_ic_power_management_power_factor_correction_controller_soic_16_texas_instruments_uc3854dwtr"
                and row["symbol"] == "Regulator_Controller:UC3854"
                and row["machine_solder"] == "Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm"):
            part["kicad_land_pattern"] = "ti_dw16_max_body_courtyard"
            part["kicad_power_review_verified"] = True
        if (key == "electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_3_microchip_mcp1700t_3302e_tt"
                and row["symbol"] == "Regulator_Linear:MCP1700x-330xxTT"
                and row["machine_solder"] == "Package_TO_SOT_SMD:SOT-23"):
            part["kicad_land_pattern"] = "microchip_mcp1700_tt"
            part["kicad_sot_regulator_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a"
                and row["symbol"] == "Regulator_Switching:TPS613222ADBV"
                and row["machine_solder"] == "Package_TO_SOT_SMD:SOT-23-5"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "ti_dbv0005a_tps613222a"
            part["kicad_sot_regulator_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
            part["kicad_pin_electrical_types"] = {"1": "passive"}
        if (key == "electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1"
                and row["symbol"] == "Regulator_Linear:AP2127K-3.3"
                and row["machine_solder"] == "Package_TO_SOT_SMD:SOT-23-5"):
            part["kicad_land_pattern"] = "diodes_ap2127_sot23_5"
            part["kicad_ap2127_review_verified"] = True
        if (key == "electronic_ic_power_management_voltage_supervisor_5_volt_soic_8_texas_instruments_tl7705bidr"
                and row["symbol"] == "Power_Supervisor:TL7705B"
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "ti_d8_max_body_courtyard"
            # Pin 6 sources current through a PNP collector and requires a
            # pulldown. Use KiCad's sourcing open-output ERC behavior.
            part["kicad_pin_electrical_types"] = {"6": "open_emitter"}
        if (key == "electronic_ic_power_management_pwm_control_circuit_dip_16_texas_instruments_tl494cn"
                and row["symbol"] == "Regulator_Controller:TL494"
                and row["machine_solder"] == "Package_DIP:DIP-16_W7.62mm"):
            part["kicad_pin_electrical_types"] = {"3": "input"}
            part["kicad_tl494cn_review_verified"] = True
        if (key in {"electronic_ic_power_management_current_mode_pwm_controller_soic_8_texas_instruments_ucc2802dtr",
                    "electronic_ic_power_management_current_mode_pwm_controller_soic_8_texas_instruments_ucc38c40dr"}
                and row["symbol"] == "Regulator_Controller:UC3842_SOIC8"
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "ti_d8_max_body_courtyard"
            part["kicad_pin_electrical_types"] = {"1": "output"}
        if (key in {"electronic_ic_power_management_current_mode_pwm_controller_soic_8_onsemi_uc2842bd1r2g",
                    "electronic_ic_power_management_current_mode_pwm_controller_soic_8_onsemi_uc3842bd1r2g",
                    "electronic_ic_power_management_current_mode_pwm_controller_soic_8_onsemi_uc3844bd1r2g"}
                and row["symbol"] == ("Regulator_Controller:UC3844_SOIC8" if key.endswith("_uc3844bd1r2g")
                                       else "Regulator_Controller:UC3842_SOIC8")
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "onsemi_case751_max_body_courtyard"
            part["kicad_pin_electrical_types"] = {"1": "output"}
        if (key == "electronic_transistor_sot_363_6_bipolar_pnp_dual_matched_pair_45_volt_100_milliamp_diodes_incorporated_bcm857bs_7_f"
                and row["symbol"] == "Transistor_BJT:MMDT3906"
                and row["machine_solder"] == "Package_TO_SOT_SMD:SOT-363_SC-70-6"):
            part["kicad_land_pattern"] = "diodes_bcm857bs_sot363"
        if (key == "electronic_ic_logic_10_bit_fet_bus_switch_tssop_24_texas_instruments_sn74cbtd3384pwr"
                and row["symbol"] == "74xx:SN74CB3Q3384APW"
                and row["machine_solder"] == "Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm"):
            part["kicad_land_pattern"] = "ti_pw24_max_body_courtyard"
            part["kicad_pin_electrical_types"] = {str(n): "passive" for n in list(range(2, 12)) + list(range(14, 24))}
        if (key == "electronic_ic_logic_dual_jk_flip_flop_set_reset_soic_16_nexperia_hef4027bt_653"
                and row["symbol"] == "4xxx:4027"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "nexperia_sot109_max_body_courtyard"
            part["kicad_nexperia_so16_logic_verified"] = True
        if (key == "electronic_ic_logic_parallel_in_serial_out_shift_register_soic_16_nexperia_hef4021bt_653"
                and row["symbol"] == "4xxx:4021"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "nexperia_sot109_max_body_courtyard"
            part["kicad_nexperia_so16_logic_verified"] = True
        if (key == "electronic_ic_logic_triple_2_channel_analog_multiplexer_demultiplexer_soic_16_nexperia_hef4053bt_653"
                and row["symbol"] == "4xxx:4053"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "nexperia_sot109_max_body_courtyard"
            part["kicad_nexperia_so16_logic_verified"] = True
        if (key == "electronic_ic_logic_serial_in_parallel_out_shift_register_latched_tri_state_soic_16_nexperia_74hc4094d_653"
                and row["symbol"] == "4xxx:HEF4094B"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "nexperia_sot109_max_body_courtyard"
            part["kicad_nexperia_so16_logic_verified"] = True
        if (key == "electronic_ic_logic_14_stage_binary_ripple_counter_oscillator_soic_16_nexperia_hef4060bt_653"
                and row["symbol"] == "4xxx:4060"
                and row["machine_solder"] == "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"):
            part["kicad_symbol_variant"] = "nexperia_hef4060_oscillator"
            part["kicad_land_pattern"] = "nexperia_sot109_max_body_courtyard"
            part["kicad_nexperia_so16_logic_verified"] = True
        if (key in {"electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tl431aidr",
                    "electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tl431cdr",
                    "electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tlv431aidr"}
                and row["symbol"] == "Reference_Voltage:TL431D"
                and row["machine_solder"] == row["hand_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"):
            part["kicad_symbol_variant"] = "tl431_so8_explicit_anodes"
            part["kicad_land_pattern"] = "ti_d8_max_body_courtyard"
        if (key == "electronic_ic_driver_dual_peripheral_driver_soic_8_texas_instruments_sn75453bdr"
                and row["symbol"] == "74xx:74LS32"
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "ti_sn75453b"
            part["kicad_land_pattern"] = "ti_d8_max_body_courtyard"
            part["kicad_no_auto_hand_solder"] = True
            part["kicad_symbol_metadata"] = {
                "Datasheet": "https://www.ti.com/lit/ds/symlink/sn75451b.pdf",
                "Description": "TI SN75453B dual OR peripheral driver, open collector, SOIC-8",
            }
        if (key == "electronic_ic_driver_peripheral_driver_soic_8_texas_instruments_sn75451bdr"
                and row["symbol"] == "74xx:74LS09"
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "ti_sn75451b"
            part["kicad_land_pattern"] = "ti_d8_max_body_courtyard"
            part["kicad_no_auto_hand_solder"] = True
            part["kicad_symbol_metadata"] = {
                "Datasheet": "https://www.ti.com/lit/ds/symlink/sn75451b.pdf",
                "Description": "TI SN75451B dual AND peripheral driver, open collector, SOIC-8",
            }
        if (key == "electronic_ic_driver_high_side_gate_driver_soic_8_infineon_ir2117strpbf"
                and row["symbol"] == "Driver_FET:IR2111"
                and row["machine_solder"] == row["hand_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"):
            part["kicad_symbol_variant"] = "infineon_ir2117"
            part["kicad_land_pattern"] = "infineon_ms012aa_recommended_lands"
            part["kicad_symbol_metadata"] = {
                "Datasheet": "https://www.infineon.com/assets/row/public/documents/24/49/infineon-ir2117-ds-en.pdf",
                "Description": "Infineon IR2117 non-inverting single high-side gate driver, SOIC-8",
            }
        if (key == "electronic_ic_driver_fluorescent_ballast_controller_dip_8_infineon_ir2520dpbf"
                and row["symbol"] == "Driver_FET:IR2153"
                and row["machine_solder"] == row["hand_solder"] == "Package_DIP:DIP-8_W7.62mm"):
            part["kicad_driver_review_verified"] = True
            part["kicad_symbol_variant"] = "infineon_ir2520d_partial"
            part["kicad_symbol_metadata"] = {
                "Datasheet": "https://www.infineon.com/assets/row/public/documents/24/49/ir2520d.pdf",
                "Description": "Infineon IR2520D adaptive ballast controller and half-bridge driver, PDIP-8",
            }
        if ((key, row["symbol"]) in {
                ("electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2101strpbf", "Driver_FET:IR2101"),
                ("electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2103strpbf", "Driver_FET:IR2103"),
                ("electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2104strpbf", "Driver_FET:IR2104"),
                ("electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2108strpbf", "Driver_FET:IR2108"),
                ("electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2109strpbf", "Driver_FET:IR2109"),
                ("electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2184strpbf", "Driver_FET:IR2184"),
                ("electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_irs2103strpbf", "Driver_FET:IRS2103"),
                ("electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2111spbf", "Driver_FET:IR2111")}
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "infineon_ir2103_family_partial"
            part["kicad_land_pattern"] = "infineon_ms012aa_recommended_lands"
            part["kicad_no_auto_hand_solder"] = True
        if ((key, row["symbol"]) in {
                ("electronic_ic_driver_self_oscillating_half_bridge_driver_soic_8_infineon_ir21531strpbf", "Driver_FET:IR21531"),
                ("electronic_ic_driver_self_oscillating_half_bridge_driver_soic_8_infineon_irs2153dstrpbf", "Driver_FET:IRS2153D")}
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "infineon_ms012aa_max_body_courtyard"
        if ((key, row["symbol"]) in {
                ("electronic_transistor_so_8_mosfet_n_channel_enhancement_mode_30_volt_13_amp_infineon_technologies_irf7413trpbf", "Transistor_FET:IRF8721PBF-1"),
                ("electronic_transistor_so_8_mosfet_n_channel_enhancement_mode_30_volt_20_amp_infineon_technologies_irf7832trpbf", "Transistor_FET:IRF8721PBF-1"),
                ("electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_20_volt_6_7_amp_infineon_technologies_irf7404trpbf", "Transistor_FET:IRF7404"),
                ("electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_30_volt_10_amp_infineon_technologies_irf7416trpbf", "Transistor_FET:IRF7404")}
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"):
            part["kicad_land_pattern"] = "infineon_ms012aa_max_body_courtyard"
            part["kicad_so8_mosfet_review_verified"] = True
        if ((key, row["symbol"], row["machine_solder"]) in {
                ("electronic_ic_microcontroller_8_bit_avr_16_kb_flash_tqfp_44_microchip_atmega16a_au", "MCU_Microchip_ATmega:ATmega16A-A", "Package_QFP:TQFP-44_10x10mm_P0.8mm"),
                ("electronic_ic_microcontroller_8_bit_avr_32_kb_flash_tqfp_44_microchip_atmega32a_au", "MCU_Microchip_ATmega:ATmega32A-A", "Package_QFP:TQFP-44_10x10mm_P0.8mm"),
                ("electronic_ic_microcontroller_8_bit_avr_128_kb_flash_tqfp_64_microchip_atmega128a_au", "MCU_Microchip_ATmega:ATmega128A-A", "Package_QFP:TQFP-64_14x14mm_P0.8mm")}
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "atmel_tqfp_courtyard"
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_power_management_high_side_power_switch_with_flag_tsot_23_5_richtek_rt9742cgj5"
                and row["symbol"] == "Power_Management:AP2171W"
                and row["machine_solder"] == "Package_TO_SOT_SMD:SOT-23-5"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "richtek_rt9742_tsot_lands"
            part["kicad_power_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_power_management_current_mode_pwm_controller_soic_8_stmicroelectronics_uc3845bd1013tr"
                and row["symbol"] == "Regulator_Controller:UC3845_SOIC8"
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "st_uc3845_so8_courtyard"
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_power_management_charge_pump_voltage_inverter_soic_8_microchip_tc7660eoa713"
                and row["symbol"] == "Regulator_SwitchedCapacitor:ICL7660"
                and row["machine_solder"] == "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "microchip_tc7660"
            part["kicad_land_pattern"] = "microchip_tc7660_oa_lands"
            part["kicad_no_auto_hand_solder"] = True
        if (key in {"electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr",
                    "electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny1604_ssnr"}
                and row["symbol"] == ("MCU_Microchip_ATtiny:ATtiny404-SS" if "attiny404" in key else "MCU_Microchip_ATtiny:ATtiny1604-SS")
                and row["machine_solder"] == "Package_SO:SOIC-14_3.9x8.7mm_P1.27mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "microchip_attiny_soic14_vdd"
            part["kicad_land_pattern"] = "microchip_soic14_sl_lands"
            part["kicad_attiny_soic14_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_converter_analog_to_digital_converter_tssop_16_texas_instruments_ads1219ipw"
                and row["symbol"] == "Analog_ADC:ADS1220xPW"
                and row["machine_solder"] == "Package_SO:TSSOP-16_4.4x5mm_P0.65mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "ti_ads1219_pw"
            part["kicad_land_pattern"] = "ti_pw16_example_lands"
            part["kicad_ads1219_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_logic_octal_bus_buffer_tri_state_tssop_20_onsemi_74vhct244amtcx"
                and row["symbol"] == "74xx:74HCT244"
                and row["machine_solder"] == "Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm"
                and not row["hand_solder"]):
            part["kicad_land_pattern"] = "onsemi_948aq_compatible_lands"
            part["kicad_remaining_logic_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_onsemi_74lcx16374mtdx"
                and row["symbol"] == "74xx:MC74LCX16245DT"
                and row["machine_solder"] == "Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "onsemi_lcx16374"
            part["kicad_land_pattern"] = "onsemi_case1201_lands"
            part["kicad_logic_48_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_nexperia_74alvc164245dgg_11"
                and row["symbol"] == "74xx:MC74LCX16245DT"
                and row["machine_solder"] == "Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "nexperia_164245"
            part["kicad_land_pattern"] = "ti_dgg48_example_lands"
            part["kicad_logic_48_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        nexperia_sot362_variants = {
            "electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_nexperia_74lvc16244adgg_118": "nexperia_sot362_buffer",
            "electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_nexperia_74lvc162245adgg_11": "nexperia_sot362_transceiver",
            "electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_nexperia_74lvc16374adgg_118": "nexperia_sot362_flipflop",
        }
        if (key in nexperia_sot362_variants and row["symbol"] == "74xx:MC74LCX16245DT"
                and row["machine_solder"] == "Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = nexperia_sot362_variants[key]
            part["kicad_land_pattern"] = "ti_dgg48_example_lands"
            part["kicad_logic_48_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        storage_variants = {
            "electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_texas_instruments_sn74alvch16374dggr": "ti_sn74alvch16374",
            "electronic_ic_logic_16_bit_d_type_transparent_latch_tri_state_tssop_48_texas_instruments_sn74lvth16373dggr": "ti_sn74lvth16373",
        }
        if (key in storage_variants and row["symbol"] == "74xx:MC74LCX16245DT"
                and row["machine_solder"] == "Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = storage_variants[key]
            part["kicad_land_pattern"] = "ti_dgg48_example_lands"
            part["kicad_logic_48_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key in {"electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_sn74abt162244dggr",
                    "electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_sn74lvth162244dggr"}
                and row["symbol"] == "74xx:MC74LCX16245DT"
                and row["machine_solder"] == "Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "ti_sn74x162244"
            part["kicad_land_pattern"] = "ti_dgg48_example_lands"
            part["kicad_logic_48_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (key == "electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_texas_instruments_sn74lvch16245adggr"
                and row["symbol"] == "74xx:MC74LCX16245DT"
                and row["machine_solder"] == "Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm"
                and not row["hand_solder"]):
            part["kicad_symbol_variant"] = "ti_sn74lvch16245a"
            part["kicad_land_pattern"] = "ti_dgg48_example_lands"
            part["kicad_logic_48_review_verified"] = True
            part["kicad_no_auto_hand_solder"] = True
        if (row["symbol"] == "Device:Q_Photo_NPN" and (key, row["machine_solder"]) in {
                ("electronic_phototransistor_through_hole_3_mm_everlight_pt204_6b", "LED_THT:LED_D3.0mm"),
                ("electronic_phototransistor_through_hole_5_mm_everlight_pt333_3b", "LED_THT:LED_D5.0mm")}):
            part["kicad_pin_remap"] = {"numbers": {"1": "2", "2": "1"}, "reason": "Everlight emitter 1, collector 2; flat side at collector 2"}
            part["kicad_land_pattern"] = "everlight_pt204_tht" if key.endswith("pt204_6b") else "everlight_pt333_tht"
            part["kicad_everlight_photo_verified"] = True
        if row["datasheet"]:
            part.setdefault("kicad_symbol_metadata", {}).update(
                Datasheet=row["datasheet"], Description=row["description"]
            )
