"""Apply exact, reviewed legacy selections. The work queue is not a build input."""

import csv
from functools import lru_cache
from pathlib import Path

from kicad_agents import reviewed_tht


R3000_DO41 = 'electronic_diode_rectifier_do_41_mdd_microdiode_semiconductor_r3000'
SP3232_NS = 'electronic_ic_interface_rs_232_transceiver_soic_16_maxlinear_sp3232eben_l_tr'
TI_DL48 = {
    'electronic_ic_logic_16_bit_bus_transceiver_tri_state_ssop_48_300mil_texas_instruments_sn74lvch16245adlr': ('SN74LVCH16245ADLR', 'C7037', 'ti_sn74lvch16245a'),
    'electronic_ic_logic_16_bit_bus_buffer_tri_state_ssop_48_300mil_texas_instruments_sn74abt162244dlrg4': ('SN74ABT162244DLRG4', 'C6916', 'ti_sn74x162244'),
    'electronic_ic_logic_16_bit_bus_transceiver_tri_state_ssop_48_300mil_texas_instruments_sn74lvth16245adlr': ('SN74LVTH16245ADLR', 'C7048', 'ti_sn74lvch16245a'),
}


# These catalogue IDs describe families with a common package and pinout.
# An order-specific record must be reviewed separately, including its suffix.
TPM_QFN = {
    'electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665':
        '337ecd79c4da25ef00e84be9c5fcf648c638fd3ef7bac895c1c31e03eefda6c7',
    'electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670':
        'cfc1f2bc55351f96aae46bfd15fa64d7c850f82c310410dd8b40000f70c4a3a9',
}
AP7361C_33 = 'electronic_ic_power_management_linear_voltage_regulator_dfn_8_diodes_ap7361c_3_3v'
CH340E = 'electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e'
FDS4935BZ = 'electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_dual_30_volt_6_9_amp_onsemi_fds4935bz'
QFN_SYMBOL_HASHES = {
    **TPM_QFN,
    'electronic_ic_converter_usb_to_serial_converter_qfn_24_wch_ch342f':
        '76cb44fef3f4ad6adb68b6fa2ebdd143ae760739c19f7a91dbbd3907eab27adb',
    'electronic_ic_converter_usb_to_serial_converter_qfn_16_3_mm_x_3_mm_wch_ch343p':
        '6d333dc2126b7b729aae705eccbf543f953c4be97e55ae328b820c59c8827b81',
}
# Pair only previously inspected symbol masters, even if a pin list looks identical.
PROMOTED_SYMBOL_HASHES = {
    **QFN_SYMBOL_HASHES,
    AP7361C_33: 'fa8ec885f956c5f3b14c3cf29c617b9ba5710f40d05a7cb9d4e8a9a34bc0ff14',
    FDS4935BZ: '927c5b8b100374a5091eeff56e042529e7b19967a73fd35f9065778a323df64f',
}
FAMILY_CAD = {
    'electronic_sensor_gnss_module_u_blox_dan_f10n': 'kicad_gnss_review_verified',
    AP7361C_33: 'kicad_power_review_verified',
    'electronic_ic_converter_usb_to_serial_converter_qfn_24_wch_ch342f': 'kicad_wch_usb_review_verified',
    **{key: f"kicad_{key.rsplit('_', 1)[1]}_review_verified" for key in TPM_QFN},
    'electronic_ic_memory_spi_nor_flash_uson_8_winbond_w25q16jvuxiq': 'kicad_winbond_ux_review_verified',
    'electronic_ic_power_monitor_current_monitor_vssop_10_texas_instruments_ina228': '',
    'electronic_ic_logic_io_expander_tssop_16_texas_instruments_pca9554pw': 'kicad_pca9554pw_review_verified',
    'electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712': 'kicad_hall_sensor_review_verified',
    'electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403': '',
}

# Exact orders. None means a part-specific master. Keep through-hole
# assemblies on the same finished hole pattern for both solder processes.
EL817_B_F = 'electronic_ic_optocoupler_phototransistor_output_optocoupler_dip_4_everlight_el817_b_f'
SRV05_4_P_T7 = 'electronic_diode_tvs_array_sot_23_6_protek_srv054pt7'
XC_CLIP = 'electronic_fuse_5_x_20_mm_clip_fuseholder_xucheng_elec_5x20_environmentally_friendly_fuse_clip_socket'
THROUGH_HOLE_CAD = {
    XC_CLIP,
    EL817_B_F,
    'electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hf32f_012_zs3',
    'electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_hf49fd_012_1h11',
    'electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jzc_32f_012_hs3_555',
    'electronic_ir_receiver_sip_3_36_khz_vishay_intertech_tsop4836',
    'electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hfd23_012_1zs',
}
TI_LEGACY_FUNCTIONS = {
    'electronic_ic_interface_quad_lvds_line_driver_soic_16_texas_instruments_sn65lvds32dr':
        'quad_lvds_line_receiver',
    'electronic_ic_logic_16_bit_registered_bus_transceiver_tssop_48_texas_instruments_sn74lvcr162245dggr':
        '16_bit_asynchronous_bus_transceiver',
}
ESP8285_H16 = 'electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16'
TI_ALVC16244_DGG = 'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_sn74alvc16244adggrg4'

XL_1010 = 'electronic_led_1010_rgb_ws2812b_xinglight_1010rgbc'
IR2136S = 'electronic_ic_driver_three_phase_gate_driver_soic_28_infineon_ir2136strpbf'
OPSCO_MINI_E = 'electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e'
MLT_8530 = 'electronic_buzzer_surface_mount_mu_rata_mlt_8530'
GT_TC026 = 'electronic_switch_tactile_through_hole_gt_tc026x_hxxx_lx'
DRAWING_CHECKS = {
    GT_TC026: ('G-Switch Electronic (HongKong) Co., Ltd.', (3.35, 3.35, None),
               ('contact_A', 'contact_A', 'contact_B', 'contact_B')),
    XL_1010: ('XINGLIGHT', (1, 1, .8), ('data_out', 'vdd', 'gnd', 'data_in')),
    OPSCO_MINI_E: ('OPSCO Optoelectronics', (3.2, 2.8, 1.78), ('gnd', 'data_in', 'vdd', 'data_out')),
    MLT_8530: ('Jiangsu Huaneng Elec', (8.5, 8.5, 3), ('+', '-')),
}
SKRK = 'electronic_switch_tactile_surface_mount_alps_alpine_skr_k'
EPM1270 = 'electronic_ic_cpld_cpld_1270_macrocells_tqfp_144_intel_altera_epm1270t144c5n'
MIXED_MASTERS = {
    EPM1270: ('EPM1270T144C5N', 'C5358', 'CPLD_Altera:EPM1270T144',
              'Package_QFP:TQFP-144_20x20mm_P0.5mm', 'kicad_epm1270t144_review_verified', ''),
    SKRK: (None, None, 'Switch:SW_Push', 'Button_Switch_SMD:SW_Push_SPST_NO_Alps_SKRK',
           'kicad_skrk_review_verified', ''),
    GT_TC026: (None, None, 'Switch:SW_Push', None, 'kicad_gt_tc026_review_verified', ''),
    XC_CLIP: ('5x20 Environmentally Friendly Fuse Clip/Socket', 'C3130', 'Connector_Generic:Conn_01x01', None, '', ''),
    IR2136S: ('IR2136STRPBF', 'C2980', None, 'Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm',
              'kicad_driver_review_verified', ''),
    XL_1010: ('XL-1010RGBC-2812B', 'C5349953', None, None, '', ''),
    OPSCO_MINI_E: ('SK6812MINI-E', 'C5149201', 'LED:SK6812MINI-E',
                   'LED_SMD:LED_SK6812MINI-E_3.2x2.8mm_P1.5mm_ReverseMount', 'kicad_opsco_reverse_review_verified', ''),
    MLT_8530: ('MLT-8530', 'C94599', 'Device:Buzzer', None, 'kicad_mlt8530_review_verified', ''),
    EL817_B_F: ('EL817(B)-F', 'C5353', 'Isolator:EL817', 'Package_DIP:DIP-4_W7.62mm', '', ''),
    SRV05_4_P_T7: ('SRV05-4-P-T7', 'C85364', 'Power_Protection:SRV05-4', None, '', ''),
    TI_ALVC16244_DGG: ('SN74ALVC16244ADGGRG4', 'C7127', None, None, 'kicad_logic_48_review_verified', ''),
    CH340E: (None, None, None, 'Package_SO:MSOP-10_3x3mm_P0.5mm', 'kicad_wch_usb_review_verified', ''),
    FDS4935BZ: ('FDS4935BZ', 'C6651', None, None, 'kicad_so8_mosfet_review_verified', ''),
    ESP8285_H16: (None, None, None, 'Package_DFN_QFN:QFN-32-1EP_5x5mm_P0.5mm_EP3.7x3.7mm',
                  'kicad_esp8285_review_verified', ''),
    'electronic_ic_converter_usb_to_serial_converter_qfn_16_3_mm_x_3_mm_wch_ch343p':
        ('CH343P', 'C2846043', None, None, 'kicad_usb_ic_review_verified', ''),
    'electronic_ic_interface_quad_lvds_line_driver_soic_16_texas_instruments_sn65lvds32dr':
        ('SN65LVDS32DR', 'C6913', None, None, 'kicad_interface_review_verified', ''),
    'electronic_ic_logic_16_bit_registered_bus_transceiver_tssop_48_texas_instruments_sn74lvcr162245dggr':
        ('SN74LVCR162245DGGR', 'C7039', None, None, 'kicad_logic_48_review_verified', ''),
    'electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hf32f_012_zs3':
        ('HF32F/012-ZS3', 'C3633', None, None, '', ''),
    'electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_hf49fd_012_1h11':
        ('HF49FD/012-1H11', 'C3639', None, None, '', ''),
    'electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jzc_32f_012_hs3_555':
        ('JZC-32F/012-HS3(555)', 'C3632', None, None, '', ''),
    'electronic_inductor_0603_10_micro_henry_taiyo_yuden_lbmf1608t100k':
        (None, None, 'Device:L', None, 'kicad_lbmf1608_review_verified', ''),
    'electronic_ic_capacitive_touch_controller_controller_soic_8_infineon_cy8cmbr3102':
        (None, None, None, None, 'kicad_cy8cmbr3102_review_verified', ''),
    'electronic_ic_memory_spi_nand_flash_1_gbit_updfn_8_micron_mt29f1g01abafdwb':
        ('MT29F1G01ABAFDWB', 'C2905686', None, None, '', ''),
    'electronic_ir_receiver_sip_3_36_khz_vishay_intertech_tsop4836':
        ('TSOP4836', 'C5140', None, None, '', ''),
    'electronic_buzzer_surface_mount_hydz_hyg9605b':
        ('HYG-9605B 5V', None, 'Device:Buzzer', None, 'kicad_hyg9605b_review_verified', ''),
    'electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hfd23_012_1zs':
        ('HFD23/012-1ZS', 'C3646', None, None, '', ''),
    'electronic_transistor_sot_363_6_bipolar_pnp_dual_general_purpose_40_volt_200_milliamp_cbi_mmdt3906dw':
        ('MMDT3906DW', 'C2836075', 'Transistor_BJT:MMDT3906', 'Package_TO_SOT_SMD:SOT-363_SC-70-6', '', ''),
    'electronic_ic_driver_darlington_array_soic_16_toshiba_uln2003afwg':
        ('ULN2003AFWG', 'C5437', 'Transistor_Array:ULN2003A', None, 'kicad_driver_review_verified', ''),
    'electronic_ic_logic_parallel_in_serial_out_shift_register_soic_16_nexperia_hef4014bt':
        ('HEF4014BT', 'C6727', None, 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm',
         'kicad_nexperia_so16_logic_verified', 'nexperia_sot109_max_body_courtyard'),
}


def verify_ordered_masters(key, part, selection):
    """Keep variant-specific selections tied to the reviewed supplier order."""
    if key in FAMILY_CAD:
        custom = 'OOMP_Custom:' + key
        symbol = 'Transistor_BJT:Q_PNP_BEC' if key.endswith('_mmbt4403') else custom
        if (any(part.get(f) for f in ('manufacturer', 'part_number_manufacturer', 'part_number_lcsc',
                                      'part_number_jlcpcb', 'kicad_symbol_variant', 'kicad_land_pattern', 'kicad_pin_remap'))
                or not key.endswith('_' + part.get('taxonomy_14', '') + '_' + part.get('taxonomy_15', ''))
                or tuple(selection.get(f, '') for f in ('symbol', 'machine_solder', 'hand_solder'))
                != (symbol, custom, '') or selection.get('allow_project_fallback') is not False
                or not part.get('kicad_assembly_note')):
            raise ValueError(f'{key}: check family, order, assembly caveats and reviewed masters')
        return
    if key in MIXED_MASTERS:
        order, code, sym, fp, flag, land = MIXED_MASTERS[key]
        maker = {EPM1270: 'Intel/Altera', EL817_B_F: 'Everlight Elec', SRV05_4_P_T7: 'ProTek Devices',
                 IR2136S: 'Infineon Technologies', XC_CLIP: 'Xucheng Elec'}.get(key)
        if key in DRAWING_CHECKS:
            maker, dimensions, labels = DRAWING_CHECKS[key]
            pins = part.get('pins') or {}
            if (tuple((part.get('dimensions_mm') or {}).get(axis) for axis in ('length', 'width', 'height')) != dimensions
                    or len(pins) != len(labels)
                    or any((pins.get(f'pin_{i}', {}).get('number'), pins.get(f'pin_{i}', {}).get('name')) != (str(i), name)
                           for i, name in enumerate(labels, 1))):
                raise ValueError(f'{key}: recheck package dimensions and numbered terminals against drawing')
        if maker and (part.get('manufacturer') != maker or part.get('part_number_jlcpcb') != code):
            raise ValueError(f'{key}: recheck manufacturer and JLCPCB order')
        if key == EPM1270 and (part.get('ic_function') != 'cpld_1270_logic_elements'
                              or part.get('taxonomy_5') != 'tqfp_144'
                              or 'Quartus' not in (part.get('kicad_assembly_note') or '')):
            raise ValueError(f'{key}: recheck MAX II T144 identity and pin assignment warning')
        if key == TI_ALVC16244_DGG and (part.get('manufacturer') != 'Texas Instruments'
                                        or part.get('part_number_jlcpcb') != code
                                        or 'Confirm order' not in (part.get('kicad_assembly_note') or '')):
            raise ValueError(f'{key}: recheck C7127 DGG package and unresolved order spelling')
        if key == CH340E and (part.get('part_number_jlcpcb')
                              or part.get('taxonomy_14') != 'wch' or part.get('taxonomy_15') != 'ch340e'):
            raise ValueError(f'{key}: confirm the E variant and MSOP-10 before using this footprint')
        if key == FDS4935BZ and (part.get('manufacturer') != 'onsemi'
                                 or part.get('part_number_jlcpcb') != code):
            raise ValueError(f'{key}: recheck the onsemi 751EB order')
        if key == ESP8285_H16 and (part.get('ic_function') != 'wifi' or part.get('part_number_jlcpcb')):
            raise ValueError(f'{key}: check ESP8285H16 Wi-Fi identity and purchase')
        if key in QFN_SYMBOL_HASHES and (
                part.get('part_number_jlcpcb') or part.get('manufacturer')
                or part.get('taxonomy_14') != 'wch' or part.get('taxonomy_15') != 'ch343p'):
            raise ValueError(f'{key}: check CH343P identity before using the reviewed lands')
        if key in TI_LEGACY_FUNCTIONS and (
                part.get('ic_function') != TI_LEGACY_FUNCTIONS[key]
                or part.get('manufacturer') != 'Texas Instruments'
                or part.get('part_number_jlcpcb') != code):
            raise ValueError(f'{key}: incorrect TI function, manufacturer or JLCPCB order')
        if key == GT_TC026:
            if (part.get('mounting_type') != 'surface_mount'
                    or part.get('taxonomy_15') != 'gt_tc026x_hxxx_lx'):
                raise ValueError(f'{key}: verify the surface-mount GT-TC026X family')
        elif key == SKRK and (part.get('part_number_jlcpcb') or
                              (part.get('taxonomy_14'), part.get('taxonomy_15')) != ('alps_alpine', 'skr_k')):
            raise ValueError(f'{key}: verify Alps SKRK family and recheck any selected order')
        elif order is None and (part.get('manufacturer') or not key.endswith(
                '_' + part.get('taxonomy_14', '') + '_' + part.get('taxonomy_15', ''))):
            raise ValueError(f'{key}: recheck family and purchase before using unassigned CAD')
        custom = 'OOMP_Custom:' + key
        expected = (sym or custom, fp or custom, (fp or custom) if key in THROUGH_HOLE_CAD else '')
        if (part.get('kicad_symbol_variant') or part.get('kicad_pin_remap')
                or part.get('kicad_land_pattern', '') != land or not part.get('kicad_assembly_note')
                or (flag and not part.get(flag))):
            raise ValueError(f'{key}: unexpected transformation or missing assembly review')
    elif key in CUSTOM_ORDERS:
        order, code = CUSTOM_ORDERS[key]
        expected = ('OOMP_Custom:' + key, 'OOMP_Custom:' + key, '')
    elif key in TI_DL48:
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


CUSTOM_ORDERS = {
    'electronic_ic_logic_10_bit_fet_bus_switch_tssop_24_texas_instruments_sn74cbt3384apwrg4':
        ('SN74CBT3384APWRG4', 'C7150'),
    'electronic_ic_power_management_buck_converter_soic_8_ep_texas_instruments_tps5430ddar':
        ('TPS5430DDAR', 'C9864'),
}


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
        if key in MIXED_MASTERS:
            flag, land = MIXED_MASTERS[key][-2:]
            if flag:
                part[flag] = True
            if land:
                part['kicad_land_pattern'] = land
            if key not in THROUGH_HOLE_CAD:
                part['kicad_no_auto_hand_solder'] = True
            part['kicad_assembly_note'] = row['description']
            verify_ordered_masters(key, part, cad)
        if key in FAMILY_CAD:
            if FAMILY_CAD[key]:
                part[FAMILY_CAD[key]] = True
            part['kicad_no_auto_hand_solder'] = True
            part['kicad_assembly_note'] = row['description']
            verify_ordered_masters(key, part, cad)
        if key in CUSTOM_ORDERS:
            verify_ordered_masters(key, part, cad)
            sheet = dict(file_source=f'parts_source/{key}/datasheet.pdf',
                         file_destination='datasheet.pdf')
            copies = part.setdefault('file_copy', [])
            if sheet not in copies:
                copies.append(sheet)
            if part['part_number_manufacturer'] == 'TPS5430DDAR':
                part['kicad_ti_power_review_verified'] = True
            part['kicad_assembly_note'] = row['description']
            part['kicad_no_auto_hand_solder'] = True
        if key == 'electronic_ic_optocoupler_gate_driver_optocoupler_sop_8_toshiba_tlp350_tp1_f':
            if (part.get('part_number_manufacturer') != 'TLP350(TP1,F)'
                    or part.get('part_number_lcsc') != 'C5003'
                    or row['symbol'] != 'OOMP_Custom:' + key
                    or row['machine_solder'] != 'OOMP_Custom:' + key or row['hand_solder']):
                raise ValueError(f'{key}: unexpected TLP350 TP1 order or selection')
            part['kicad_assembly_note'] = row['description']
            part['kicad_no_auto_hand_solder'] = True
        if key == 'electronic_ic_power_management_buck_converter_wson_8_ep_2x2_texas_instruments_tps62067dsgr':
            if (part.get('part_number_manufacturer') != 'TPS62067DSGR'
                    or part.get('part_number_lcsc') != 'C7098'
                    or row['symbol'] != 'OOMP_Custom:' + key
                    or row['machine_solder'] != 'OOMP_Custom:' + key or row['hand_solder']):
                raise ValueError(f'{key}: unexpected TPS62067 DSG order or selection')
            part['kicad_ti_power_review_verified'] = True
            part['kicad_assembly_note'] = row['description']
            part['kicad_no_auto_hand_solder'] = True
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
