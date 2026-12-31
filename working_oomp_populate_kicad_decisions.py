"""Exact CAD exceptions. The live review queue is never a build input."""

import csv
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from oomp_populate_helper import build_oomp_id


KINDS = ('symbol', 'machine_solder', 'hand_solder')
HOLE_LIBRARY = 'OOMP_MountingHole'

# Passive contacts only. Logical positions do not establish the view of
# the purchased header, cable, socket or keyed mate. Gate on the original
# order as well as the exact taxonomy and asset hashes in the CSV.
PASSIVE_CONTACTS = {
    'electronic_connector_header_1_27_mm_pitch_through_hole_50_pin':
        ('C3408', '1.27-1*50PStraight pin', 1, 50),
    'electronic_connector_header_2_mm_pitch_through_hole_40_pin':
        ('C3411', '2.0-1*40PStraight Pin Header', 1, 40),
    'electronic_connector_header_2_mm_pitch_through_hole_dual_row_80_pin':
        ('C3412', '2.0-2*40PStraight pin', 2, 40),
    'electronic_connector_header_2_mm_pitch_through_hole_40_pin_boomele_boom_precision_elec_2_0_1_40pfemale':
        ('C7243', '2.0-1*40PFemale', 1, 40),
    'electronic_connector_header_2_mm_pitch_through_hole_dual_row_80_pin_boomele_boom_precision_elec_2_0_2_40pfemale':
        ('C7242', '2.0-2*40PFemale', 2, 40),
    'electronic_connector_header_2_mm_pitch_through_hole_right_angle_dual_row_80_pin':
        ('C3407', '2.0-2*40PBend', 2, 40),
    'electronic_connector_header_2_mm_pitch_through_hole_right_angle_40_pin':
        ('C3413', '2.0-1*40PReverse bent pin', 1, 40),
    'electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_80_pin':
        ('C2333', '2.54-2*40PPin', 2, 40),
    'electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_dual_row_80_pin':
        ('C3410', '2.54-2*40PBend', 2, 40),
    'electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_10_pin':
        ('C5665', '2.54-2*5P2.54 mm pitch 2×5 pin IDC box header', 2, 5),
    # C3406 and C3405 have stale "2×5" prose after the order prefix.
    # Preserve the raw JLC text. Its separate specification confirms the count.
    'electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_16_pin':
        ('C3406', '2.54-2*8P2.54 mm pitch 2×5 pin IDC box header', 2, 8),
    'electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_20_pin':
        ('C3405', '2.54-2*10P2.54 mm pitch 2×5 pin IDC box header', 2, 10),
    'electronic_connector_idc_box_header_2_mm_pitch_through_hole_dual_row_10_pin':
        ('C5661', '2.0-2*5PStraight IDC Header, No Ejector', 2, 5),
    'electronic_connector_jst_ph_2_mm_pitch_through_hole_2_pin_boomele_boom_precision_elec_ph_2a':
        ('C2319', 'PH-2A', 1, 2),
    'electronic_connector_jst_ph_2_mm_pitch_through_hole_3_pin_boomele_boom_precision_elec_ph_3a':
        ('C2320', 'PH-3A', 1, 3),
    'electronic_connector_jst_ph_2_mm_pitch_through_hole_4_pin_boomele_boom_precision_elec_ph_4a':
        ('C2321', 'PH-4A', 1, 4),
    'electronic_connector_jst_ph_2_mm_pitch_through_hole_5_pin_boomele_boom_precision_elec_ph_5a':
        ('C2322', 'PH-5A', 1, 5),
    'electronic_connector_jst_ph_2_mm_pitch_through_hole_right_angle_6_pin_boomele_boom_precision_elec_ph_6aw':
        ('C5662', 'PH-6AW', 1, 6),
    'electronic_connector_xh_2_5_mm_pitch_through_hole_3_pin':
        ('C2316', 'XH-3A', 1, 3),
    'electronic_connector_xh_2_5_mm_pitch_through_hole_5_pin':
        ('C2318', 'XH-5A', 1, 5),
    'electronic_connector_xh_2_5_mm_pitch_through_hole_6_pin':
        ('C5663', 'XH-6A', 1, 6),
    'electronic_connector_terminal_block_3_81_mm_pitch_right_angle_4_pin':
        ('C7245', 'WJ15EDGRC-3.81-04P-14-00A', 1, 4),
    'electronic_connector_terminal_block_5_08_mm_pitch_right_angle_2_pin':
        ('C3697', 'WJ2EDGRC-5.08-02P-14-00A', 1, 2),
}


SCHEMATIC_ONLY = {
    'electronic_connector_dc_power_jack_through_hole_right_angle_boomele_boom_precision_elec_dc003_with_head_1_0':
        ('BOOMELE(Boom Precision Elec)', 'DC003With head 1.0', 'C3791', 'Connector:Barrel_Jack_Switch'),
    'electronic_capacitor_3216_avx_a_tantalum_4_7_micro_farad_16_volt':
        (None, None, None, 'Device:C_Polarized'),
    'electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs':
        (None, None, None, 'Connector_Audio:AudioJack4'),
    'electronic_connector_usb_c_surface_mount_12_pin_usb_c_12_pin_generic':
        (None, None, None, 'Connector:USB_C_Receptacle_USB2.0_16P'),
    'electronic_switch_roller_encoder_through_hole_roller_encoder_switch':
        (None, None, None, 'Device:RotaryEncoder_Switch'),
    'electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s':
        (None, None, None, 'Switch:SW_DIP_x03'),
    'electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_6_pin_wurth_electronics_61030621121':
        ('Würth Elektronik', '61030621121', None, 'Connector_Generic:Conn_02x03_Odd_Even'),
    'electronic_battery_coin_cell_6_8_mm_maxell_ml414h': (None, None, None, 'Device:Battery_Cell'),
    'electronic_crystal_2016_surface_mount_4_pin_26_mhz_20_pf_txc_nx3225gd': (None, None, None, 'Device:Crystal'),
    'electronic_led_1206_bottom_green': ('Inolux', 'IN-S126ATG', None, 'Device:LED'),
    'electronic_transistor_sot_23_bipolar_pnp':
        (None, None, None, 'Transistor_BJT:Q_PNP_BCE'),
    'electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode':
        (None, None, None, 'Transistor_FET:Q_NMOS_GDS'),
    'electronic_transformer_surface_mount_usb_coilcraft_rfcmf1220100m4t':
        ('Walsin Technology Corporation', 'RFCMF1220100M4T', None, 'Device:Filter_EMI_LL'),
    'electronic_crystal_3225_surface_mount_4_pin_3_579545_mhz_20_pf':
        (None, None, None, 'Device:Crystal'),
    'electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf':
        (None, None, None, 'Connector_Generic:Conn_01x04'),
    'electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1':
        (None, None, None, 'Connector:Conn_Coaxial'),
    'electronic_connector_sma_edge_mount':
        (None, None, None, 'Connector:Conn_Coaxial'),
    'electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb':
        (None, None, None, 'Connector:USB_B_Micro'),
    'electronic_switch_tactile_surface_mount_ck_pts636':
        ('C&K', None, None, 'Switch:SW_Push'),
    'electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_3015b':
        ('Jiangsu Huaneng Elec', 'HND-3015B', 'C2881', 'Device:Buzzer'),
    'electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_2310b':
        ('Jiangsu Huaneng Elec', 'HND-2310B', 'C2877', 'Device:Buzzer'),
    'electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_2319':
        ('Jiangsu Huaneng Elec', 'HND-2319', 'C2878', 'Device:Buzzer'),
    'electronic_ntc_thermistor_through_hole_10_ohm_1_a_ruilon_ntc_10d_9':
        ('RUILON(Shenzhen Ruilongyuan Elec)', 'NTC 10D-9', 'C3790', 'Device:Thermistor_NTC'),
    'electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jzc_33f_012_hs3_555':
        ('HF(Xiamen Hongfa Electroacoustic)', 'JZC-33F/012-HS3（555）', 'C3634', 'Relay:Relay_SPST-NO'),
    'electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jqx_105f_1_012d_1hs':
        ('HF(Xiamen Hongfa Electroacoustic)', 'JQX-105F-1/012D-1HS', 'C3631', 'Relay:Relay_SPST-NO'),
    'electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_903_232a1011d10100':
        ('Jing Extension of the Electronic Co.', '903-232A1011D10100', 'C5393', 'Connector:USB_A'),
    'electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_901_211a1021d10100':
        ('Jing Extension of the Electronic Co.', '901-211A1021D10100', 'C2346', 'Connector:USB_A'),
    'electronic_connector_usb_a_surface_mount_4_pin_shenzhen_jing_tuo_jin_electronics_912121a2023s10100':
        (None, '912-121A2023S10100', 'C42428', 'Connector:USB_A'),
    'electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_902_131a1021d10100':
        ('Jing Extension of the Electronic Co.', '902-131A1021D10100', 'C2344', 'Connector:USB_A'),
    'electronic_connector_usb_a_through_hole_4_pin_jing_extension_of_the_electronic_co_902_131a1011d10100':
        ('Jing Extension of the Electronic Co.', '902-131A1011D10100', 'C2345', 'Connector:USB_A'),
    'electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073':
        ('SHOU HAN', 'TYPE-C 16PIN 2MD(073)', 'C2765186', 'Connector:USB_C_Receptacle_USB2.0_16P'),
    'electronic_fuse_2_8_x_7_1_mm_glass_plugin_disposable_littelfuse_0251_500nrt1l':
        ('Littelfuse', '0251.500NRT1L', 'C3108', 'Device:Fuse'),
    'electronic_fuse_3_6_x_10_mm_glass_plugin_disposable_xucheng_elec_3f_1000212000r1n':
        ('Xucheng Elec', '3F.1000212000R1N', 'C3100', 'Device:Fuse'),
    'electronic_fuse_5_mm_square_plugin_disposable_xucheng_elec_5te_10002r1bt':
        ('Xucheng Elec', '5TE.10002R1BT', 'C3098', 'Device:Fuse'),
    'electronic_ntc_thermistor_through_hole_5_ohm_2_a_ruilon_ntc_5d_7':
        ('RUILON(Shenzhen Ruilongyuan Elec)', 'NTC 5D-7', 'C5385', 'Device:Thermistor_NTC'),
    'electronic_diode_bridge_rectifier_gbu_mdd_microdiode_semiconductor_gbu808':
        ('MDD(Microdiode Semiconductor)', 'GBU808', 'C3072', 'Device:D_Bridge_+AA-'),
    'electronic_diode_bridge_rectifier_kbl_mdd_microdiode_semiconductor_kbl608':
        ('MDD(Microdiode Semiconductor)', 'KBL608', 'C3079', 'Device:D_Bridge_+AA-'),
    'electronic_connector_gnss_header_2_mm_pitch_surface_mount_20_pin_plug_in_conn_02x10_gnss_plug_in_header':
        (None, None, None, 'Connector_Generic:Conn_02x10_Odd_Even'),
    'electronic_connector_header_1_27_mm_pitch_surface_mount_10_pin_socket_header_female_5x2_1_27_mm_smd':
        (None, None, None, 'Connector_Generic:Conn_02x05_Odd_Even'),
    'electronic_connector_jst_1_25_mm_pitch_surface_mount_6_pin_locking_jst_smd_1_25_mm_6_locking':
        (None, None, None, 'Connector_Generic:Conn_01x06'),
    'electronic_capacitor_6_3_mm_diameter_7_7_mm_tall_electrolytic_220_micro_farad_10_volt':
        (None, None, None, 'Device:C_Polarized'),
    'electronic_capacitor_8_mm_diameter_14_5_mm_tall_electrolytic_680_micro_farad_16_volt':
        (None, None, None, 'Device:C_Polarized'),
    'electronic_capacitor_8_mm_diameter_6_5_mm_tall_electrolytic_220_micro_farad_10_volt':
        (None, None, None, 'Device:C_Polarized'),
    'electronic_inductor_0806_2_2_micro_henry':
        (None, None, None, 'Device:L'),
}


# The recipe is local to this exact ID. An empty order denotes family-level
# electrical evidence and must be revisited when purchasing data arrives.
SYMBOL_RECIPES = {
    'electronic_switch_rotary_encoder_red_green_push_button_through_hole_top_up_ec12plgrsdvf_d_25k_24_32_07_6h_h':
        ('Top-Up Industry', 'EC12PLGRSDVF-D-25K-24-32/07-6H(H)', None, 'EC12PLGRSDVF-D-25K-24-32/07-6H(H)'),
    'electronic_display_lcd_character_16_by_2_backlight_yellow': (None, None, None, '16x2 parallel reference'),
    'electronic_crystal_smd_5050_8p_surface_mount_saw_resonator_made_in_china_ndr_420_315_8p':
        ('Made in China', 'NDR 420 315 8P', 'C2275', 'NDR 5x5 SAW reference'),
    'electronic_switch_navigation_surface_mount_7_5_mm': (None, None, None, 'Navigation 7.5 mm'),
    'electronic_switch_navigation_surface_mount_9_9_mm': (None, None, None, 'Navigation 9.9 mm'),
    'electronic_ic_sensor_hall_effect_sot_23_5_silicon_labs_si7211_b_00_iv':
        (None, None, None, 'Si7211-B-00-IV'),
    'electronic_ic_sensor_hall_effect_sot_23_silicon_labs_si7201_b_06_iv':
        (None, None, None, 'Si7201-B-06-IV'),
    'electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01':
        (None, None, None, 'LTR-507ALS-01'),
    'electronic_ic_microcontroller_wifi_bluetooth_module_esp_12s_espressif_esp_12s':
        (None, None, None, 'ESP-12S Wi-Fi'),
    'electronic_sensor_mq_6_pin': (None, None, None, 'MQ six terminals'),
    'electronic_display_tft_2_inch_240_x_320_pixel_ips_spi_12_pin_szhtc_qt200h1201':
        ('SZHTC', 'QT200H1201', None, 'QT200H1201'),
    'electronic_led_1205_rgb': (None, None, None, 'RGB common unknown'),
    'electronic_transistor_sot_363_6_mosfet_n_channel_dual': (None, None, None, 'Dual NMOS independent'),
    'electronic_sensor_pir_3_pin_am312': (None, None, None, 'AM312'),
    'electronic_photointerrupter_dip_4_everlight_itr8105':
        ('Everlight Elec', 'ITR8105', 'C5116', 'ITR8105'),
    'electronic_photointerrupter_dip_4_everlight_itr8402_a':
        ('Everlight Elec', 'ITR8402-A', 'C5117', 'ITR8402-A'),
    'electronic_antenna_3216_surface_mount_ceramic_yageo_ant3216ll00r2400a':
        ('Yageo', 'ANT3216LL00R2400A', None, 'ANT3216LL00R2400A'),
    'electronic_ic_audio_audio_player_so_16_my_semi_my1690x_16s':
        (None, None, None, 'MY1690X-16S'),
    'electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_dual_30_volt_5_amp_apec_advanced_power_elec_ap4953gm':
        ('APEC(Advanced Power Elec)', 'AP4953GM', 'C6193', 'AP4953GM dual PMOS'),
    'electronic_connector_usb_a_through_hole_8_pin_right_angle_jing_extension_of_the_electronic_co_907_111a1012d10200':
        ('Jing Extension of the Electronic Co.', '907-111A1012D10200', 'C2341', 'Stacked USB-A'),
    'electronic_connector_coin_cell_holder_through_hole_cr1220':
        (None, None, None, 'CR1220 holder'),
    'electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit':
        (None, None, None, 'microSD friction'),
    'electronic_connector_micro_sd_push_push_micro_sd_external_pin':
        (None, None, None, 'microSD push-push'),
    'electronic_fuse_5_x_20_mm_bracket_fuseholder_xucheng_elec_5x20_blx_atype_fuse_holder_xc_7':
        ('Xucheng Elec', '5x20 BLX-AType Fuse holder XC-7', 'C3131', 'BLX-A holder'),
    'electronic_ic_power_management_voltage_reference_to_92_3_jiangsu_changjing_electronics_technology_co_ltd_cj431_ta':
        ('Jiangsu Changjing Electronics Technology Co., Ltd.', 'CJ431-TA', 'C2080', 'CJ431-TA'),
    'electronic_sensor_particulate_matter_module_bosch_bmv080': (None, None, None, 'BMV080'),
    'electronic_connector_header_1_27_mm_pitch_through_hole_dual_row_100_pin':
        ('BOOMELE(Boom Precision Elec)', '1.27-2*50PPin', 'C3409', 'Header 2x50'),
    'electronic_ic_optocoupler_gate_driver_optocoupler_soic_6_toshiba_tlp701_tp_f':
        ('TOSHIBA', 'TLP701(TP,F)', 'C5006', 'TLP701'),
    'electronic_ic_logic_spdt_analog_switch_soic_8_vishay_intertech_dg419dy_t1_e3':
        ('Vishay Intertech', 'DG419DY-T1-E3', 'C6581', 'DG419DY-T1-E3'),
    'electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_toshiba_tlp185_gb_tplse':
        ('TOSHIBA', 'TLP185(GB-TPL,SE', 'C7240', 'TLP185(SE)'),
    'electronic_sensor_gnss_module_u_blox_neo_f10n': (None, None, None, 'NEO-F10N'),
}
SCHEMATIC_ONLY.update({key: (*order[:3], 'OOMP_Custom:' + key) for key, order in SYMBOL_RECIPES.items()})


def approved_schematic(part, row):
    key = row['id']
    if key in PASSIVE_CONTACTS:
        code, order, banks, count = PASSIVE_CONTACTS[key]
        maker = 'Ningbo Kangnex Elec' if code in ('C7245', 'C3697') else 'BOOMELE(Boom Precision Elec)'
        master = f'Connector_Generic:Conn_{banks:02d}x{count:02d}' + ('_Odd_Even' if banks == 2 else '')
    else:
        maker, order, code, master = SCHEMATIC_ONLY[key]
    return (part.get('manufacturer') == maker and part.get('part_number_manufacturer') == order
            and part.get('part_number_lcsc') == code and part.get('part_number_jlcpcb') in (None, code)
            and row['symbol'] == master and row['reason'].strip()
            and not row['machine_solder'] and not row['hand_solder'])


@lru_cache(maxsize=1)
def decisions():
    result = {}
    path = Path(__file__).with_name('config') / 'kicad_review_decisions.csv'
    with path.open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream):
            key, mode = row['id'], row['decision']
            if not key or key in result or mode not in (
                    'recheck', 'partial_approved', 'mounting_hole', 'not_applicable', 'cad_optional'):
                raise ValueError(f'Invalid or duplicate CAD decision for {key}')
            if mode == 'partial_approved':
                if not (row['symbol'] or row['machine_solder']) or not row['asset_digest']:
                    raise ValueError(f'Expected an approved CAD subset for {key}')
                if row['hand_solder'] and not row['machine_solder']:
                    raise ValueError(f'Hand footprint requires an approved machine footprint for {key}')
                if row['symbol'] and row['machine_solder'] and not row['reason'].strip():
                    raise ValueError(f'Independent CAD approvals require a compatibility blocker for {key}')
            elif any(row[k] for k in KINDS):
                raise ValueError(f'Unexpected partial selections for {key}')
            if mode in ('not_applicable', 'cad_optional') and not row['reason'].strip():
                raise ValueError(f'Missing CAD exemption reason for {key}')
            if mode == 'cad_optional' and not key.startswith('electronic_heatsink_'):
                raise ValueError(f'Optional mechanical CAD is restricted to heatsinks: {key}')
            result[key] = row
    return result


def decision_for(part):
    # Use the taxonomy in both population and rebuilds. Never trust an ID
    # copied into the metadata of a different part.
    return decisions().get(build_oomp_id(part.copy()), {})


def partial_matches(row, assets):
    if row.get('decision') != 'partial_approved':
        return False
    signature = sorted((a['kind'], a['source'], a['source_sha256'], a['sha256']) for a in assets)
    return hashlib.sha256(json.dumps(signature).encode()).hexdigest() == row['asset_digest']


def hole_name(key):
    return key.removeprefix('mechanical_mounting_hole_')


def apply_decision(part):
    row = decision_for(part)
    if not row:
        return
    mode = row['decision']
    selection = part['kicad']
    selection['allow_project_fallback'] = False
    if mode == 'recheck':
        # The selections are leads only. select_sources holds publication
        # until review replaces this row with an exact master registration.
        return
    if mode in ('not_applicable', 'cad_optional'):
        if any(selection.get(k) for k in KINDS):
            raise ValueError(f"{row['id']} is exempt from CAD but selects a PCB master")
        part['pcb_mountable'] = mode == 'cad_optional'
        selection.update(applicability='not_applicable', reason=row['reason'])
    elif mode == 'partial_approved':
        if row['id'] in PASSIVE_CONTACTS or row['id'] in SCHEMATIC_ONLY:
            if not approved_schematic(part, row):
                selection.update(dict.fromkeys(KINDS, ''))
                if part.get('kicad_assembly_note') == row['reason']:
                    part.pop('kicad_assembly_note')
                part.setdefault('kicad_review_blocked', 'Verify order and symbol. ' + row['reason'])
                return
            part['kicad_assembly_note'] = row['reason']
            part.pop('kicad_review_blocked', None)
        selection.update({k: row[k] for k in KINDS})
    elif mode == 'mounting_hole':
        key = row['id']
        size = part['hole_size_mm']
        x, y = size['x'], size['y']
        shape, plating = part['hole_style'], part['hole_plating']
        token = f'{x:g}_mm' + (f'_x_{y:g}_mm' if shape == 'slot' else '')
        if (f"mechanical_mounting_hole_{token.replace('.', '_')}_{shape}_{plating}" != key
                or (shape == 'round' and (x != y or part['hole_diameter_mm'] != x))):
            raise ValueError(f'{key} dimensions disagree with taxonomy')
        name = HOLE_LIBRARY + ':' + hole_name(key)
        symbol = 'Mechanical:MountingHole' + ('_Pad' if plating == 'plated' else '')
        selection.update(symbol=symbol, machine_solder=name, hand_solder=name)
