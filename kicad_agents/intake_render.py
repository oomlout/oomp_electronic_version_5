"""Create an explicitly labelled Blender studio placeholder from an intake STEP."""
from __future__ import annotations
import hashlib
import copy
import json
import os
import math
import re
import shutil
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS = Path(__file__).resolve().parent

def intake_recipe(part, report, directory, recipes):
    """Reuse package geometry with explicit, part-specific marking evidence."""
    marking = part.get('package_marking')
    if not marking:
        return None
    template_id = marking['template_part_id']
    template = recipes.get(template_id)
    source = ROOT / 'parts' / template_id / 'working.yaml'
    if not template or not source.is_file():
        raise ValueError('No reviewed package template available for this marking')
    import yaml
    reference = yaml.safe_load(source.read_text(encoding='utf-8'))
    array = template.get('family') == 'chip_resistor_array' and part.get('taxonomy_2') == 'resistor_array'
    regulator = (template.get('family') == 'integrated_circuit' and template.get('package') == 'sot_223_3'
                 and part.get('taxonomy_2') == 'ic' and part.get('taxonomy_5') == 'sot_223_3'
                 and part.get('kicad', {}).get('machine_solder') == 'Package_TO_SOT_SMD:SOT-223-3_TabPin2'
                 and reference.get('kicad', {}).get('machine_solder') == part['kicad']['machine_solder'])
    charger = (template.get('family') == 'integrated_circuit' and template.get('package') == 'sot_23_5'
               and part.get('manufacturer') == 'Microchip Technology'
               and part.get('part_number_manufacturer') == 'MCP73831T-2ACI/OT'
               and part.get('taxonomy_2') == 'ic' and part.get('taxonomy_5') == 'sot_23_5'
               and part.get('kicad', {}).get('machine_solder') == 'Package_TO_SOT_SMD:SOT-23-5'
               and reference.get('kicad', {}).get('machine_solder') == part['kicad']['machine_solder']
               and marking.get('text') == 'KD' and marking.get('datasheet_page') == 19)
    # Micrel M9999-072908-A p. 2 prints an underbar below QT only.
    mic5225_codes = {'MIC5225-3.3YM5-TR': 'QT33', 'MIC5225-1.8YM5-TR': 'QT18',
                     'MIC5225-5.0YM5-TR': 'QT50'}
    mic5225 = (template.get('family') == 'integrated_circuit' and template.get('package') == 'sot_23_5'
               and part.get('taxonomy_2') == 'ic' and part.get('taxonomy_5') == 'sot_23_5'
               and part.get('manufacturer') == 'Microchip Technology'
               and part.get('kicad', {}).get('machine_solder') == 'Package_TO_SOT_SMD:SOT-23-5'
               and reference.get('kicad', {}).get('machine_solder') == part['kicad']['machine_solder']
               and part.get('part_number_manufacturer') in mic5225_codes
               and marking.get('text') == mic5225_codes[part['part_number_manufacturer']]
               and marking.get('datasheet_page') == 2)
    sot753_codes = {'74AHC1G125GV,125': 'A25', '74AHCT1G125GV,125': 'C25'}
    sot753 = (template.get('family') == 'integrated_circuit' and template.get('package') == 'sot_23_5'
              and part.get('taxonomy_2') == 'ic' and part.get('taxonomy_5') == 'sot_23_5'
              and part.get('manufacturer') == 'Nexperia'
              and part.get('kicad', {}).get('machine_solder') == 'Package_TO_SOT_SMD:SOT-23-5'
              and reference.get('kicad', {}).get('machine_solder') == part['kicad']['machine_solder']
              and part.get('part_number_manufacturer') in sot753_codes
              and marking.get('text') == sot753_codes[part['part_number_manufacturer']]
              and marking.get('datasheet_page') == 2)
    mosfet_codes = {'DMG2305UX-7': ('23X', 1.15), 'DMG2307L-7': ('G24', 1.1),
                    'DMG3415U-7': ('34P', 1.1)}
    mosfet_identity = mosfet_codes.get(part.get('part_number_manufacturer'))
    mosfet = (template.get('family') == 'integrated_circuit' and template.get('package') == 'sot_23_3'
              and part.get('manufacturer') == 'Diodes Incorporated' and mosfet_identity is not None
              and part.get('taxonomy_2') == 'transistor' and part.get('taxonomy_3') == 'sot_23'
              and part.get('kicad', {}).get('machine_solder') == 'Package_TO_SOT_SMD:SOT-23'
              and reference.get('kicad', {}).get('machine_solder') == part['kicad']['machine_solder']
              and marking.get('text') == mosfet_identity[0] and marking.get('datasheet_page') == 1)
    taj = (template.get('family') == 'tantalum_capacitor'
           and template.get('package') == 'tantalum_3216_avx_a'
           and template.get('marking', {}).get('policy') == 'avx_taj_illustrative'
           and part.get('taxonomy_2') == 'capacitor' and part.get('taxonomy_3') == '3216_avx_a'
           and part.get('taxonomy_5') == '10_micro_farad' and part.get('taxonomy_6') == '16_volt'
           and part.get('manufacturer') == 'KYOCERA AVX'
           and part.get('part_number_manufacturer') == 'TAJA106K016RNJ'
           and part.get('kicad', {}).get('machine_solder') == 'Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A'
           and reference.get('kicad', {}).get('machine_solder') == part['kicad']['machine_solder']
           and marking['text'] == '106 C' and marking.get('datasheet_page') == 1)
    capacitor = (template.get('family') == 'chip_capacitor' and
                 (template.get('package'), part.get('taxonomy_3'), part.get('kicad', {}).get('machine_solder')) in {
                     ('1210_imperial_3225_metric', '1210', 'Capacitor_SMD:C_1210_3225Metric'),
                     ('0805_imperial_2012_metric', '0805', 'Capacitor_SMD:C_0805_2012Metric'),
                     ('0603_imperial_1608_metric', '0603', 'Capacitor_SMD:C_0603_1608Metric'),
                     ('0402_imperial_1005_metric', '0402', 'Capacitor_SMD:C_0402_1005Metric')}
                 and template.get('marking', {}).get('policy') == 'unmarked_illustration'
                 and part.get('taxonomy_2') == 'capacitor'
                 and marking['text'] == '')
    resistor = (template.get('family') == 'chip_resistor'
                and (template.get('package'), part.get('taxonomy_3'), part.get('kicad', {}).get('machine_solder')) in {
                    ('0603_imperial', '0603', 'Resistor_SMD:R_0603_1608Metric'),
                    ('0603_imperial_1608_metric', '0603', 'Resistor_SMD:R_0603_1608Metric'),
                    ('0805_imperial', '0805', 'Resistor_SMD:R_0805_2012Metric'),
                    ('1206_imperial', '1206', 'Resistor_SMD:R_1206_3216Metric')}
                and part.get('taxonomy_2') == 'resistor'
                and reference.get('kicad', {}).get('machine_solder') == part['kicad']['machine_solder']
                and bool(marking['text']))
    unmarked_resistor = (template.get('family') == 'chip_resistor' and template.get('package') == '0402_imperial'
                         and template.get('marking', {}).get('policy') == 'none'
                         and part.get('taxonomy_2') == 'resistor' and part.get('taxonomy_3') == '0402'
                         and part.get('kicad', {}).get('machine_solder') == 'Resistor_SMD:R_0402_1005Metric'
                         and reference.get('kicad', {}).get('machine_solder') == part['kicad']['machine_solder']
                         and marking['text'] == '' and 'datasheet_page' in marking)
    if not (array or regulator or charger or mic5225 or sot753 or mosfet or capacitor or taj or resistor or unmarked_resistor):
        raise ValueError('Unsupported package template for this marking')
    if not (capacitor or charger or mic5225 or sot753 or mosfet) and any((reference.get(k) or '') != (part.get(k) or '') for k in ('taxonomy_2', 'taxonomy_3', 'taxonomy_5')):
        raise ValueError('Render template package does not match the intake part')
    model = template.get('model', {})
    matches = [m for m in report.get('models', []) if m.get('footprint') == part.get('kicad', {}).get('machine_solder')
               and str(m.get('file', '')).replace('\\', '/').endswith('/' + str(model.get('relative_path', '')))
               and m.get('sha256') == model.get('sha256')]
    if not matches:
        raise ValueError('Render template model does not match the verified intake footprint and model hash')
    source_record = ROOT / part['zcode_part_source']
    if 'photo_url' in marking:
        evidence_file = source_record
        evidence = {'file': evidence_file.relative_to(ROOT).as_posix(),
                    'sha256': hashlib.sha256(evidence_file.read_bytes()).hexdigest(),
                    'document': 'Reference-only distributor product image; URL recorded in intake',
                    'url': marking['photo_url'], 'rule': marking['evidence_note'],
                    'source_record': part['zcode_part_source']}
        appearance = 'Marking observed in reference-only distributor image; production lots may vary. Font, ink and placement are illustrative.'
    else:
        evidence_file = source_record.parent / marking.get('evidence_pdf', 'datsheet.pdf')
        if evidence_file.resolve().parent != source_record.parent.resolve():
            raise ValueError('Package marking evidence PDF must be beside the source definition')
        if not evidence_file.is_file():
            raise FileNotFoundError('A saved datsheet.pdf is required to substantiate the package marking')
        from pypdf import PdfReader
        if marking['datasheet_page'] > len(PdfReader(str(evidence_file)).pages):
            raise ValueError('Package marking page is outside the saved datasheet')
        evidence = {'file': evidence_file.relative_to(ROOT).as_posix(),
                    'sha256': hashlib.sha256(evidence_file.read_bytes()).hexdigest(),
                    'page': marking['datasheet_page'], 'document': ('Intake marking evidence PDF' if 'evidence_pdf' in marking else 'Intake part datasheet'),
                    'rule': marking['evidence_note'], 'source_record': part['zcode_part_source']}
        appearance = 'Marking text is documented; font, ink and placement are illustrative.'
    recipe = copy.deepcopy(template)
    recipe['represented_manufacturer'] = part.get('manufacturer') or part.get('taxonomy_14') or 'Manufacturer identified in intake evidence'
    recipe['represented_mpn'] = part.get('part_number_manufacturer', directory.name)
    if taj:
        dimensions = part.get('dimensions_mm', {})
        if ([dimensions.get(k) for k in ('length', 'width', 'maximum_height')] != [3.2, 1.6, 1.8]
                or model.get('expected_bounds_mm') != [3.2, 1.6, 1.8]):
            raise ValueError('TAJ case A requires the verified 3216-18 envelope')
        recipe['marking'].update(case='A', capacitance_code='106', rated_voltage_v='16',
                                 evidence=evidence, appearance_status=marking['evidence_note'])
        return recipe
    if mosfet:
        dimensions = part.get('dimensions_mm', {})
        if [dimensions.get(k) for k in ('length', 'width', 'overall_width_across_leads', 'maximum_height', 'lead_pitch')] != [2.9, 1.3, 2.4, mosfet_identity[1], .915]:
            raise ValueError('MOSFET illustration requires the sourced SOT-23 dimensions')
        bounds = model.get('expected_bounds_mm', [])
        if len(bounds) != 3 or bounds[:2] != [2.5, 3.0] or bounds[2] != 1.2:
            raise ValueError('MOSFET illustration requires matching model bounds')
        recipe['model']['display_scale_xyz'] = [1., 1., dimensions['maximum_height'] / bounds[2]]
        recipe['appearance_status'] = ('KiCad SOT-23 model scaled to the documented maximum package height; '
                                       'body colour, finish and marking placement are illustrative.')
        recipe['marking'].update(policy='illustrative_literal', text=mosfet_identity[0], evidence=evidence,
                                 appearance_status=('Fixed product code is documented; the variable YM date '
                                                    'code is omitted. Font, ink and placement are illustrative.'))
        return recipe
    if charger or mic5225 or sot753:
        dimensions = part.get('dimensions_mm', {})
        expected = [2.9, 1.5, 2.75, 1.1, .95] if sot753 else [2.9, 1.6, 2.8, 1.45, .95]
        if [dimensions.get(k) for k in ('length', 'width', 'overall_width_across_leads', 'maximum_height', 'lead_pitch')] != expected:
            raise ValueError('SOT-23-5 illustration requires the sourced SOT-23-5 dimensions')
        bounds = model.get('expected_bounds_mm', [])
        if len(bounds) != 3 or bounds[:2] != [2.8, 2.9] or bounds[2] <= 0:
            raise ValueError('SOT-23-5 illustration requires matching model bounds')
        recipe['model']['display_scale_xyz'] = [1., 1., dimensions['maximum_height'] / bounds[2]]
        recipe['appearance_status'] = (f"KiCad SOT-23-5 model is scaled to the {dimensions['maximum_height']} mm maximum height; "
                                       'body colour, finish and marking placement are illustrative.')
        if mic5225 or sot753:
            for field in ('underline', 'underline_character', 'underline_prefix'):
                recipe['marking'].pop(field, None)
            recipe['marking'].update(policy='verified_literal', text=marking['text'], evidence=evidence,
                                     appearance_status=marking['evidence_note'])
            if mic5225:
                recipe['marking']['underline_prefix'] = 2
            if sot753:
                # Nexperia's marking table places pin 1 below the left end of
                # the readable code; the KiCad model's pin-1 dot is fixed.
                recipe['marking']['rotation_degrees'] = 270
            return recipe
        recipe['marking'].update(policy='illustrative_literal', text='KD', evidence=evidence,
                                 appearance_status=('Fixed KD product code is documented; the variable '
                                                    'two-character traceability code is omitted. Font, ink '
                                                    'and placement are illustrative.'))
        return recipe
    if resistor and part.get('taxonomy_3') in {'0805', '1206'}:
        dimensions = part.get('dimensions_mm', {})
        bounds = model.get('expected_bounds_mm', [])
        nominal = [dimensions.get(k) for k in ('length', 'width', 'height')]
        if (len(bounds) != 3 or any(not isinstance(v, (int, float)) or v <= 0 for v in nominal + bounds)
                or any(not 0.85 <= target / actual <= 1.15 for target, actual in zip(nominal, bounds))):
            raise ValueError('Resistor illustration requires sourced dimensions close to the verified model')
        recipe['model']['display_scale_xyz'] = [target / actual for target, actual in zip(nominal, bounds)]
        recipe['appearance_status'] = ('KiCad resistor model scaled to sourced nominal package dimensions; '
                                       'body colour, terminal finish and marking placement are illustrative.')
    if array and str(recipe['represented_mpn']).startswith('YC164-') and recipe['represented_manufacturer'] == 'YAGEO':
        dimensions = part.get('dimensions_mm', {})
        bounds = model.get('expected_bounds_mm', [])
        if (len(bounds) != 3 or bounds[:2] != [dimensions.get('width'), dimensions.get('length')]
                or dimensions.get('height') != 0.6 or bounds[2] <= 0):
            raise ValueError('YC164 illustration requires matching package dimensions and sourced nominal thickness')
        recipe['model']['display_scale_xyz'] = [1., 1., dimensions['height'] / bounds[2]]
        recipe['appearance_status'] = ('KiCad array model scaled to the YC164 nominal 0.60 mm thickness; '
                                       'body colour, terminal finish and marking placement are illustrative.')
    if unmarked_resistor:
        dimensions = part.get('dimensions_mm', {})
        if [dimensions.get(k) for k in ('length', 'width', 'height')] != model['expected_bounds_mm']:
            raise ValueError('An unmarked 0402 illustration requires matching nominal model dimensions')
        recipe['marking'].update(policy='none', evidence=evidence, appearance_status=marking['evidence_note'])
        recipe['marking'].pop('text', None)
        return recipe
    if capacitor:
        dimensions = part.get('dimensions_mm', {})
        bounds = model['expected_bounds_mm']
        if ([dimensions.get('length'), dimensions.get('width')] != bounds[:2]
                or not dimensions.get('height') or bounds[2] <= 0):
            raise ValueError('An MLCC illustration requires matching length and width and a nominal height')
        recipe['model']['display_scale_xyz'] = [1., 1., dimensions['height'] / bounds[2]]
        recipe['appearance_status'] = (f"KiCad {part['taxonomy_3']} package scaled to the nominal component height of "
                                       f"{dimensions['height']:g} mm. Body colour and terminal finish are illustrative.")
        recipe['marking'].update(text='', evidence=evidence, appearance_status=marking['evidence_note'])
        return recipe
    if resistor:
        # These fields describe the reference resistor, not its package.  The
        # selected part's documented literal code replaces the template rule.
        for key in ('resistance_ohm', 'tolerance_percent'):
            recipe['marking'].pop(key, None)
    for key in ('underline', 'underline_character'):
        recipe['marking'].pop(key, None)
        if key in marking:
            recipe['marking'][key] = marking[key]
    recipe['marking'].update(policy='verified_literal', text=marking['text'], evidence=evidence)
    recipe['marking']['appearance_status'] = appearance
    return recipe

def apply_placement(mesh_path, placement):
    """Apply the footprint's KiCad model scale, XYZ rotation and offset in mm."""
    values={'offset':(0.,0.,0.),'scale':(1.,1.,1.),'rotate':(0.,0.,0.)}
    for expression in placement:
        match=re.fullmatch(r'\(\s*(offset|scale|rotate)\s+\(\s*xyz\s+([^\s]+)\s+([^\s]+)\s+([^\s\)]+)\s*\)\s*\)', expression)
        if not match: raise ValueError('Unsupported KiCad model placement: '+str(expression))
        values[match[1]]=tuple(float(match[i]) for i in (2,3,4))
    if any(not math.isfinite(v) for triple in values.values() for v in triple):
        raise ValueError('Non-finite KiCad model placement')
    if any(v <= 0 for v in values['scale']): raise ValueError('Invalid KiCad model scale')
    groups=json.loads(mesh_path.read_text(encoding='utf-8'))
    angles=[math.radians(x) for x in values['rotate']]
    for group in groups:
        for point in group['vertices']:
            x,y,z=(point[i]*values['scale'][i] for i in range(3))
            for axis,angle in enumerate(angles):
                c,s=math.cos(angle),math.sin(angle)
                if axis==0: y,z=y*c-z*s,y*s+z*c
                elif axis==1: x,z=x*c+z*s,-x*s+z*c
                else: x,y=x*c-y*s,x*s+y*c
            point[:]=[x+values['offset'][0],y+values['offset'][1],z+values['offset'][2]]
    mesh_path.write_text(json.dumps(groups),encoding='utf-8')

def blender_path():
    configured = os.environ.get('OOMP_BLENDER')
    if configured: return configured
    found = shutil.which('blender')
    if found: return found
    base = Path(os.environ.get('ProgramFiles', 'C:/Program Files')) / 'Blender Foundation'
    paths = sorted(base.glob('Blender */blender.exe'), reverse=True) if base.is_dir() else []
    if not paths: raise FileNotFoundError('Install Blender or set OOMP_BLENDER to blender.exe')
    return str(paths[0])

def cad_python():
    configured = os.environ.get('OOMP_INTAKE_CAD_PYTHON')
    if configured: return configured
    local = Path('C:/ai_local_z_ai/intake_render_env/Scripts/python.exe')
    for candidate in (ROOT / 'tmp/intake_render_env/Scripts/python.exe', local):
        if candidate.is_file():
            return str(candidate)
    return sys.executable

_REVIEWED_LED_RENDERERS = {
    'electronic_display_tft_2_2_inch_240_x_320_pixel_14_pin_tianma_tm022hdh26': 'display_render_tianma_tm022hdh26',
    'electronic_switch_rotary_encoder_red_green_push_button_through_hole_top_up_ec12plgrsdvf_d_25k_24_32_07_6h_h': 'display_render_top_up_ec12plgr_6h',
    'electronic_connector_fpc_1_mm_pitch_surface_mount_15_pin_right_angle_bottom_contact_flip_lock_molex_200528_0150': 'display_render_molex_200528_0150',
    'electronic_module_wifi_atmel_atwinc1500_mr210pa': 'display_render_atmel_atwinc1500_mr210pa',
    'electronic_switch_toggle_spdt_through_hole_right_angle_on_on_toptek_mts_102_c3': 'display_render_toptek_mts_102_c3',
    'electronic_ic_rf_fm_transceiver_qfn_20_ep_skyworks_si4721_b20_gmr': 'display_render_skyworks_si4721',
    'electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_itg_3200': 'display_render_itg_3200',
    'electronic_ic_driver_led_16_channel_tssop_24_ep_allegro_microsystems_a6282elptr_t': 'display_render_allegro_a6282_lp',
    'electronic_ic_driver_rgb_led_fsop_8_worldsemi_ws2811f': 'display_render_worldsemi_ws2811f',
    'electronic_ic_sensor_humidity_temperature_dfn_6_ep_te_connectivity_10142048_20': 'display_render_te_htu31d',
    'electronic_module_heart_rate_receiver_rmcm_01_polar_electro_39025074': 'display_render_polar_rmcm01',
    'electronic_transistor_sc_72_mosfet_n_channel_enhancement_mode_50_volt_onsemi_5ln01sp': 'display_render_onsemi_5ln01sp',
    'electronic_inductor_cdrh2d18_surface_mount_4_7_micro_henry_sumida_cdrh2d18_hpnp_4r7nc': 'display_render_sumida_cdrh2d18_hpnp_4r7nc',
    'electronic_module_wifi_802_11_b_g_roving_networks_rn_131g': 'display_render_roving_networks_rn131g',
    'electronic_inductor_npi75c_surface_mount_220_micro_henry_nic_components_npi75c221ktrf': 'display_render_nic_npi75c221ktrf',
    'electronic_connector_header_2_mm_pitch_through_hole_dual_row_2_pin_male_molex_0877580216': 'display_render_molex_0877580216',
    'electronic_sensor_microphone_analog_bottom_port_lga_6_analog_devices_admp401acez_rl': 'display_render_admp401',
    'electronic_connector_audio_jack_3_5_mm_trrs_right_angle_surface_mount_4ucon_18510': 'display_render_4ucon_18510',
    'electronic_connector_picoblade_1_25_mm_pitch_surface_mount_2_pin_vertical_tin_molex_0533980271': 'display_render_molex_0533980271',
    'electronic_module_bluetooth_class_2_audio_microchip_rn52_i_rm': 'display_render_microchip_rn52',
    'electronic_module_bluetooth_audio_bluecreation_bc127': 'display_render_bluecreation_bc127',
    'electronic_module_gps_trimble_63530_00': 'display_render_trimble_63530',
    'electronic_ic_sensor_infrared_preamplifier_qfn_8_vishay_vsop38338': 'display_render_vishay_vsop38338',
    'electronic_display_led_matrix_8_x_8_pixel_red_row_cathode_16_pin_lucky_light_kwm_20882cvb': 'display_render_kwm_20882cvb',
    'electronic_ic_interface_obd_to_uart_interpreter_qfn_28_obd_solutions_stn1110_i_mm': 'display_render_obd_stn1110',
    'electronic_ic_sensor_gas_carbon_dioxide_lga_20_ep_sensirion_scd41_d_r2': 'display_render_sensirion_scd41',
    'electronic_module_sensor_gas_carbon_dioxide_sensirion_scd30': 'display_render_sensirion_scd30',
    'electronic_ic_sensor_ambient_light_uv_chipled_6_lite_on_ltr_390uv_01': 'display_render_lite_on_ltr_390uv_01',
    'electronic_ic_sensor_ambient_light_chipled_4_lite_on_ltr_329als_01': 'display_render_lite_on_ltr_329als_01',
    'electronic_ic_sensor_magnetometer_3_axis_wlp_4_memsic_mmc5603nj': 'display_render_memsic_mmc5603nj',
    'electronic_ic_interface_video_on_screen_display_tssop_28_ep_maxim_integrated_max7456eui_plus': 'display_render_maxim_max7456_u28e',
    'electronic_sensor_distance_time_of_flight_lga_12_rf_digital_rfd77402': 'display_render_rfd77402',
    'electronic_sensor_temperature_infrared_90_degree_to_39_4_melexis_mlx90614esf_baa_000_tu': 'display_render_mlx90614esf_baa',
    'electronic_ic_driver_h_bridge_motor_to_220_11_texas_instruments_lmd18201t_nopb': 'display_render_lmd18201t_nopb',
    'electronic_sensor_transmissive_optical_10_mm_gap_through_hole_sharp_gp1a57hrj00f': 'display_render_gp1a57hrj00f',
    'electronic_ic_microcontroller_risc_v_fe310_qfn_48_sifive_fe310_g000': 'display_render_fe310_g000',
    'electronic_transistor_to_220_mosfet_n_channel_enhancement_mode_60_volt_onsemi_rfp30n06le': 'display_render_rfp30n06le',
    'electronic_relay_power_spdt_non_latching_3_volt_through_hole_omron_g5le_1_dc3': 'display_render_g5le_1_dc3',
    'electronic_inductor_cdrh5d28_surface_mount_22_micro_henry_sumida_cdrh5d28np_220nc': 'display_render_cdrh5d28np_220nc',
    'electronic_inductor_cdrh3d28_surface_mount_10_micro_henry_sumida_cdrh3d28np_100nc': 'display_render_cdrh3d28np_100nc',
    'electronic_inductor_sder041h_surface_mount_2_2_micro_henry_cyntec_sder041h_2r2ms': 'display_render_sder041h_2r2ms',
    'electronic_ic_microcontroller_xtensa_qfn_48_espressif_esp32_pico_v3_02': 'display_render_esp32_pico_v3_02',
    'electronic_connector_terminal_block_4_mm_surface_mount_3_pin_right_angle_push_in_wago_2060_403_998_404': 'display_render_wago2060403',
    'electronic_ic_sensor_ultraviolet_c_tqfn_12_rohm_ml8511_00fcz05b': 'display_render_rohm_ml8511',
    'electronic_ic_sensor_pressure_hlga_10_stmicroelectronics_lps25hbtr': 'display_render_st_lps25hb',
    'electronic_ic_sensor_pressure_hlga_10_stmicroelectronics_lps22hbtr': 'display_render_st_lps22hb',
    'electronic_inductor_2_5_mm_x_2_mm_2_2_micro_henry_sumida_252012cdmcdds_2r2mc': 'display_render_sumida_252012cdmcdds',
    'electronic_connector_dc_power_jack_through_hole_right_angle_same_sky_pj_102a': 'display_render_pj_102a',
    'electronic_ic_sensor_temperature_digital_dsbga_6_texas_instruments_tmp119aiybgr': 'display_render_ti_tmp119_ybg',
    'electronic_ic_sensor_humidity_temperature_wson_8_ep_texas_instruments_hdc3021dehr': 'display_render_ti_hdc3021_deh',
    'electronic_ic_driver_h_bridge_motor_hvssop_10_ep_texas_instruments_drv8830dgqr': 'display_render_ti_drv8830_dgq',
    'electronic_ic_power_management_buck_converter_adjustable_vson_hr_6_texas_instruments_tps62827dmqr': 'display_render_ti_tps62827_dmq',
    'electronic_ic_power_management_linear_voltage_regulator_5_volt_to_220_3_texas_instruments_lm2940ct_5_0_nopb': 'display_render_lm2940ct_5_0_nopb',
    'electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme688': 'display_render_bosch_bme688',
    'electronic_ic_microcontroller_avr_8_bit_qfn_20_microchip_attiny85_20mu': 'display_render_attiny85_20mu',
    'electronic_ic_clock_management_real_time_clock_calendar_hvson_8_ep_4x4_nxp_pcf8523tk_1_118': 'display_render_nxp_pcf8523tk',
    'electronic_crystal_5032_surface_mount_4_pin_27_mhz_18_pf_50_ohm_esr_abracon_abm3b_27_000mhz_b2_t': 'display_render_abracon_abm3b_27_000',
    'electronic_crystal_5032_surface_mount_4_pin_24_mhz_18_pf_50_ohm_esr_abracon_abm3b_24_000mhz_b2_t': 'display_render_abracon_abm3b_24_000',
    'electronic_ic_sensor_barometric_pressure_lga_8_nxp_mpl3115a2r1': 'display_render_mpl3115a2r1',
    'electronic_transformer_signal_21_3_mm_x_16_mm_1_to_1_tamura_ttc_105': 'display_render_tamura_ttc_105',
    'electronic_inductor_2_4_mm_x_2_4_mm_2_2_micro_henry_taiyo_yuden_nrh2412t2r2mngh': 'display_render_nrh2412t2r2mngh',
    'electronic_crystal_3225_surface_mount_4_pin_20_mhz_10_pf_40_ohm_esr_tkd_sx32y020000ba1t001': 'display_render_tkd_sx32y020',
    'electronic_switch_dip_switch_surface_mount_spst_6_position_recessed_actuator_nidec_components_chs_06b': 'display_render_nidec_chs06b',
    'electronic_connector_hdmi_type_a_surface_mount_19_pin_right_angle_gold_stewart_connector_ss_53000_001': 'display_render_stewart_ss53000',
    'electronic_ic_sensor_infrared_receiver_smd_3_everlight_irm_v538t_tr1': 'display_render_irm_v538t',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_4_pin_right_angle_top_contact_slide_lock_4ucon_08644': 'display_render_fpc_08644',
    'electronic_module_development_board_esp32_s3_devkitc_espressif_esp32_s3_devkitc_1_n8': 'display_render_esp32_s3_devkitc_1_n8',
    'electronic_battery_holder_aaa_through_hole_2_cell_series_memory_protection_devices_bh2aaapc': 'display_render_mpd_bh2aaapc',
    'electronic_module_bluetooth_low_energy_nrf52832_raytac_mdbt42q_512kv2': 'display_render_raytac_mdbt42q_512kv2',
    'electronic_crystal_2016_surface_mount_4_pin_25_mhz_8_pf_80_ohm_esr_ndk_nx2016sa_25mhz_std_czs_2': 'display_render_ndk_nx2016sa_25',
    'electronic_crystal_5032_surface_mount_4_pin_14_7456_mhz_10_pf_70_ohm_esr_abracon_abm3b_14_7456mhz_10_1_u_t': 'display_render_abracon_abm3b_14_7456',
    'electronic_connector_dc_power_jack_through_hole_right_angle_sofng_dc_002_t13': 'display_render_dc_002_t13',
    'electronic_crystal_6715_surface_mount_4_pin_32_768_khz_7_pf_65000_ohm_esr_epson_q13mc14620001': 'display_render_mc146_7pf',
    'electronic_potentiometer_slide_60_mm_10000_ohm_adafruit_4219': 'display_render_adafruit_4219',
    'electronic_inductor_8_mm_x_8_mm_6_8_micro_henry_ze_zenr8040t6r8m_6_8uh': 'display_render_zenr8040t6r8m',
    'electronic_switch_slide_surface_mount_sp3t_rongli_msk_13c01': 'display_render_msk_13c01',
    'electronic_inductor_5_mm_x_5_mm_8_2_micro_henry_ze_zenr5040t8r2m_8_2uh': 'display_render_zenr5040t8r2m',
    'electronic_oscillator_7050_surface_mount_4_pin_24_576_mhz_3_3_volt_hcmos_abracon_asv_24_576mhz_ej_t': 'display_render_abracon_asv_24576',
    'electronic_oscillator_3225_surface_mount_4_pin_16_mhz_3_3_volt_cmos_abracon_ase_16_000mhz_l_c_t': 'display_render_abracon_ase_16',
    'electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_16_pin_shrouded_hanxia_hx_jn2_54_2x8p_zz_h8_9': 'display_render_hxjn25416',
    'electronic_inductor_5_mm_x_5_mm_4_7_micro_henry_tdk_vlc5045t_4r7m': 'display_render_vlc5045t_4r7m',
    'electronic_display_oled_1_5_inch_128_x_128_pixel_white_25_pin_ritdisplay_rtd9922102000': 'display_render_rtd9922102000',
    'electronic_switch_rotary_encoder_24_pulse_push_button_through_hole_bourns_pec11r_4215f_s0024': 'display_render_pec11r4215f',
    'electronic_resistor_10_watt_through_hole_1_ohm_yageo_sqp10ajb_1r0': 'display_render_sqp10a',
    'electronic_capacitor_array_4_x_0603_22_pico_farad_8_pin_kyocera_avx_w3a45a220kat2a': 'display_render_w3a45a220kat2a',
    'electronic_connector_micro_usb_surface_mount_5_pin_right_angle_molex_105017_0001': 'display_render_molex_105017_0001',
    'electronic_connector_displayport_full_size_surface_mount_20_pin_right_angle_gold_molex_47272_0001': 'display_render_molex_47272_0001',
    'electronic_switch_tactile_through_hole_right_angle_sparkfun_com_10791': 'display_render_com_10791',
    'electronic_switch_keyboard_mx_tactile_clicky_blue_cherry_mx2a_e1nw': 'display_render_cherry_mx2a_e1nw',
    'electronic_connector_fpc_0_3_mm_pitch_surface_mount_51_pin_right_angle_dual_contact_back_flip_molex_502250_5191': 'display_render_molex5022505191',
    'electronic_ic_microcontroller_risc_v_32_bit_qfn_28_ep_4x4_wch_ch32v203g6u6': 'display_render_ch32v203g6u6',
    'electronic_display_lcd_16_x_2_character_green_backlight_16_pin_sparkfun_lcd_00255': 'display_render_lcd00255',
    'electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_sofng_tf_001b': 'display_render_tf001b',
    'electronic_speaker_through_hole_30_mm_8_ohm_sanco_emb_3008a': 'display_render_emb3008a',
    'electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_32_pin_female_hong_cheng_hc_pm254_8_5h_2x16pz': 'display_render_hc_pm254_2x16',
    'electronic_potentiometer_trimmer_4_mm_50000_ohm_bourns_3314j_1_503e': 'display_render_bourns_3314j_1_503e',
    'electronic_connector_usb_type_a_surface_mount_right_angle_male_reversible_korean_hroparts_u_g_08ws_w_01': 'display_render_hro_ug08ws',
    'electronic_module_development_board_esp32_thing_sparkfun_dev_13907': 'display_render_esp32_thing',
    'electronic_connector_keyboard_choc_surface_mount_2_pin_hot_swap_socket_kailh_cpg135001s30': 'display_render_kailh_cpg135001s30',
    'electronic_ic_driver_dual_h_bridge_motor_powerso_20_stmicroelectronics_l298p': 'display_render_l298p',
    'electronic_module_sensor_imu_fmi_im19': 'display_render_im19',
    'electronic_ic_sensor_radar_60_ghz_fccsp_50_acconeer_a111_001_t_r': 'display_render_a111',
    'electronic_ic_sensor_pressure_barometric_lga_8_epcos_b39000t5400p810': 'display_render_t5400',
    'electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_sht40_ad1b_r2': 'display_render_sht40',
    'electronic_ic_sensor_accelerometer_3_axis_lga_12_kionix_kx134_1211': 'display_render_kx134',
    'electronic_sensor_microphone_analog_bottom_port_lga_8_vesper_vm2020aa': 'display_render_vm2020',
    'electronic_ic_clock_management_real_time_clock_son_10_micro_crystal_rv_1805_c3_ta_qc': 'display_render_rv1805c3',
    'electronic_module_gnss_rtk_u_blox_neo_m8p_2': 'display_render_neo_m8p_2',
    'electronic_module_gnss_rtk_quectel_lg580p03aamd_sh': 'display_render_lg580p',
    'electronic_module_sensor_air_velocity_renesas_fs3000_1005': 'display_render_fs3000',
    'electronic_ic_sensor_temperature_digital_wlcsp_6_ams_as6212_awlt_s': 'display_render_as6212',
    'electronic_module_gnss_rtk_u_blox_zed_x20p_00b': 'display_render_zed_x20p_00b',
    'electronic_module_wifi_particle_p1reel': 'display_render_particle_p1',
    'electronic_ic_sensor_time_of_flight_olga_12_stmicroelectronics_vl53l1cxv0fy_1': 'display_render_vl53l1x',
    'electronic_module_gnss_timing_septentrio_mosaic_t': 'display_render_mosaic_t',
    'electronic_ic_interface_ethernet_phy_10_100_wqfn_24_texas_instruments_dp83825irmqr': 'display_render_dp83825irmqr',
    'electronic_ic_sensor_spectral_visible_6_channel_lga_20_ams_osram_as72653_blgt': 'display_render_as72653_blgt',
    'electronic_ic_sensor_spectral_visible_nir_6_channel_lga_20_ams_osram_as72652_blgt': 'display_render_as72652_blgt',
    'electronic_ic_sensor_spectral_nir_6_channel_lga_20_ams_osram_as72651_blgt': 'display_render_as72651_blgt',
    'electronic_ic_sensor_gas_refrigeration_lga_12_renesas_zmod4450ai1v': 'display_render_zmod4450ai1v',
    'electronic_ic_sensor_ambient_light_oplga_6_vishay_veml6030': 'display_render_veml6030',
    'electronic_crystal_2520_surface_mount_4_pin_12_mhz_10_pf_100_ohm_esr_huaxin_cm4012m00010001': 'display_render_huaxin_cm4012',
    'electronic_crystal_dt_26_surface_mount_2_pin_32_768_khz_12_5_pf_35000_ohm_esr_raltron_r26_32_768_12_5_ext_smd_tr': 'display_render_raltron_r26_ext',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_top_entry_female_without_posts_sullins_nppc202kfms_rc': 'display_render_sullins_nppc202kfms',
    'electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_40_pin_tall_female_4ucon_12313': 'display_render_4ucon_12313',
    'electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_push_4ucon_19646': 'display_render_4ucon_19646',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_bottom_entry_female_without_posts_4ucon_10956': 'display_render_4ucon_10956',
    'electronic_connector_fpc_1_mm_pitch_surface_mount_4_pin_right_angle_dual_contact_non_zif_4ucon_12969': 'display_render_4ucon_12969',
    'electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_surface_mount_4ucon_19269': 'display_render_4ucon_19269',
    'electronic_module_dc_dc_converter_5_volt_200_milliamp_recom_power_rfb_0505s': 'display_render_rfb_0505s',
    'electronic_ic_microcontroller_arm_cortex_m4f_qfn_48_ep_nordic_semiconductor_nrf52832_qfaa_r': 'display_render_nrf52832_qfaa_r',
    'electronic_module_lora_bluetooth_low_energy_northern_mechatronics_nm180100ltr': 'display_render_nm180100ltr',
    'electronic_ic_power_management_buck_converter_vqfn_hr_12_texas_instruments_lmr33630brnxr': 'display_render_lmr33630brnxr',
    'electronic_sensor_microphone_analog_bottom_port_lga_5_invensense_ics_40180': 'display_render_ics_40180',
    'electronic_inductor_cr75_surface_mount_68_micro_henry_sumida_cr75np_680kc': 'display_render_sumida_cr75np_680kc',
    'electronic_led_3215_side_view_rgb_b3dq3brg_harvatek_b3dq3brg_05c0001l3u1930': 'display_render_b3dq3brg',
    'electronic_ic_interface_ethernet_mac_phy_lfcsp_40_analog_devices_adin1110bcpz': 'display_render_adin1110bcpz',
    'electronic_module_zigbee_xbee_3_micro_digi_international_xb3_24acm_j': 'display_render_digi_xb3_24acm_j',
    'electronic_module_zigbee_xbee_3_micro_digi_international_xb3_24aum_j': 'display_render_digi_xb3_24aum_j',
    'electronic_module_gnss_globaltop_gms_3302': 'display_render_globaltop_gms_3302',
    'electronic_transistor_sot_523_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmp21d0ut_7': 'display_render_dmp21d0ut',
    'electronic_module_gnss_timing_u_blox_zed_f9t_00b': 'display_render_zed_f9t_00b',
    'electronic_module_gnss_rtk_u_blox_zed_f9k_00b': 'display_render_zed_f9k_00b',
    'electronic_inductor_13_mm_x_13_mm_27_micro_henry_bourns_sdr1307_270ml': 'display_render_sdr1307_270ml',
    'electronic_led_side_looking_infrared_940nm_water_clear_lite_on_lte_302': 'display_render_lte302',
    'electronic_module_cellular_lte_m_nb_iot_gps_nordic_semiconductor_nrf9160_sica_r': 'display_render_nrf9160_sica_r',
    'electronic_inductor_5_mm_x_5_mm_3_3_micro_henry_tdk_vlc5045t_3r3n': 'display_render_vlc5045t_3r3n',
    'electronic_sensor_microphone_analog_bottom_port_lga_6_knowles_sph8878lr5h_1': 'display_render_knowles_sph8878',
    'electronic_ic_clock_management_real_time_clock_calendar_dfn_10_ep_nxp_pcf85063atl_1_118': 'display_render_pcf85063atl',
    'electronic_module_wifi_bluetooth_u_blox_nora_w306_00b': 'display_render_nora_w306_00b',
    'electronic_module_bluetooth_low_energy_nrf52840_u_blox_nina_b306_00b': 'display_render_nina_b306_00b',
    'electronic_led_chipled_lens_infrared_940_nm_osram_sfh_4045n': 'display_render_sfh_4045n',
    'electronic_connector_header_1_27_mm_pitch_surface_mount_dual_row_10_pin_keyed_samtec_ftsh_105_01_f_dv_k': 'display_render_ftsh_105_01_f_dv_k',
    'electronic_module_wifi_espressif_esp32_wrover_ie_n16r8': 'display_render_esp32_wrover_ie_n16r8',
    'electronic_module_wifi_espressif_esp32_c6_wroom_1_n16': 'display_render_esp32_c6_wroom_1_n16',
    'electronic_ic_interface_bidirectional_level_translator_8_bit_vqfn_20_texas_instruments_txs0108ergyr': 'display_render_txs0108ergyr',
    'electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_b_012': 'display_render_opsco_sk6812minib',
    'electronic_ic_optocoupler_dual_phototransistor_soic_8_vishay_ild213t': 'display_render_ild213t',
    'electronic_module_gnss_u_blox_sam_m10q_00b': 'display_render_ublox_sam_m10q',
    'electronic_connector_picoblade_1_25_mm_pitch_surface_mount_3_pin_right_angle_tin_molex_532610371': 'display_render_molex_532610371',
    'electronic_ic_microcontroller_32_bit_arm_cortex_m4f_1024_kb_flash_bga_81_ambiq_ama3b1kk_kbr_b0': 'display_render_ambiq_ama3b1kk_kbr',
    'electronic_switch_stomp_3pdt_latching_through_hole_taiwan_alpha_sf17010f_0302_21r_l': 'display_render_alpha_sf17010f',
    'electronic_ic_memory_serial_flash_128_megabit_wson_8_macronix_mx25l12833fzni_10g': 'display_render_macronix_mx25l12833fzn',
    'electronic_inductor_0805_10_micro_henry_tdk_mlz2012m100wt000': 'display_render_tdk_mlz2012m100w',
    'electronic_antenna_puck_16_mm_diameter_1_575_ghz_te_connectivity_1513634_1': 'display_render_te_1513634_1',
    'electronic_diplexer_0805_698_to_960_mhz_1710_to_2700_mhz_tdk_dpx202700dt_4162a1': 'display_render_tdk_dpx202700dt',
    'electronic_inductor_2_5_mm_x_2_mm_2_2_micro_henry_sunlord_wpn252012h2r2mty01': 'display_render_sunlord_wpn252012h',
    'electronic_crystal_3215_surface_mount_2_pin_32_768_khz_7_pf_80000_ohm_esr_abracon_abs07aig_32_768khz_7_t': 'display_render_abracon_abs07aig_7',
    'electronic_crystal_2520_surface_mount_4_pin_40_mhz_10_pf_40_ohm_esr_epson_fa_20h_40_0000mf10z_k3': 'display_render_epson_fa_20h_40',
    'electronic_crystal_2016_surface_mount_4_pin_16_mhz_12_pf_100_ohm_esr_yxc_crystal_oscillators_x201616mob4si': 'display_render_yxc_x201616mob4si',
    'electronic_connector_usb_a_surface_mount_4_pin_right_angle_gold_molex_480371000': 'display_render_molex_480371000',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_10_pin_male_samtec_tsm_110_01_l_sv': 'display_render_samtec_tsm_110_01_l_sv',
    'electronic_display_oled_1_8_inch_160_x_32_pixel_white_13_pin_wisechip_ug_6032cswbga1': 'display_render_wisechip_ug_6032cswbga1',
    'electronic_battery_holder_pp3_through_hole_leaf_contact_memory_protection_devices_bc9vpc': 'display_render_mpd_bc9vpc',
    'electronic_connector_xlr_3_pin_male_right_angle_neutrik_nc3maah_1': 'display_render_neutrik_nc3maah_1',
    'electronic_antenna_chip_11_8_mm_x_11_5_mm_1_575_ghz_molex_1462160001': 'display_render_molex_1462160001',
    'electronic_oscillator_7050_surface_mount_4_pin_16_mhz_3_3_volt_hcmos_abracon_asv_16_000mhz_ej_t': 'display_render_abracon_asv_16',
    'electronic_oscillator_5032_surface_mount_4_pin_33_mhz_1_8_to_3_3_volt_lvcmos_abracon_asflmb_33_000mhz_ly_t': 'display_render_abracon_asflmb_33',
    'electronic_connector_xlr_3_pin_female_right_angle_neutrik_nc3faah1': 'display_render_neutrik_nc3faah1',
    'electronic_diode_tvs_array_dfn1210_6_wurth_elektronik_824012823': 'display_render_wurth_824012823',
    'electronic_antenna_chip_3_mm_x_5_mm_1_575_ghz_molex_1462350001': 'display_render_molex_1462350001',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_male_samtec_tsm_120_01_l_dv': 'display_render_samtec_tsm_120_01_l_dv',
    'electronic_inductor_4_9_mm_x_4_9_mm_15_micro_henry_murata_lqh5bpn150m38l': 'display_render_murata_lqh5bpn150m38l',
    'electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl': 'display_render_ck_ayz0202',
    'electronic_fuse_radial_5_08_mm_resettable_0_25_amp_72_volt_littelfuse_rxef025': 'display_render_littelfuse_rxef025',
    'electronic_ic_sensor_humidity_temperature_lcc_8_sensirion_sht15': 'display_render_sensirion_sht15',
    'electronic_crystal_3225_surface_mount_4_pin_24_mhz_8_pf_50_ohm_esr_raltron_rh100_24_000_8_1015_ext_tr_ns1': 'display_render_raltron_rh100_24_000',
    'electronic_crystal_4520_surface_mount_3_pin_ceramic_resonator_4_mhz_15_pf_murata_electronics_cstcr4m00g53_r0': 'display_render_cstcr4m00g53_r0',
    'electronic_module_gnss_rtk_septentrio_410501': 'display_render_septentrio_410501',
    'electronic_transistor_powerflat_3_3_mm_x_3_3_mm_8_mosfet_p_channel_enhancement_mode_30_volt_stmicroelectronics_stl9p3llh6': 'display_render_stl9p3llh6',
    'electronic_connector_rj45_8p8c_surface_mount_recessed_shielded_dual_led_rch_rc01812': 'display_render_rch_rc01812',
    'electronic_connector_thermocouple_miniature_type_k_through_hole_horizontal_omega_pcc_smp_k_5': 'display_render_omega_pcc_smp_k_5',
    'electronic_ferrite_bead_0402_30_ohm_murata_blm15pd300sn1d': 'display_render_blm15pd300sn1d',
    'electronic_display_oled_0_91_inch_128_x_32_pixel_white_15_pin_eastrising_er_oled0_91_1w': 'display_render_er_oled0_91_1w',
    'electronic_ic_sensor_infrared_receiver_heimdall_4_vishay_tsop75338wtr': 'display_render_tsop75338wtr',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_shrouded_sullins_sbh11_nbpc_d20_sm_bk': 'display_render_sullins_sbh11_nbpc_d20_sm_bk',
    'electronic_fuse_1210_resettable_1_1_amp_16_volt_littelfuse_1210l110_16wr': 'display_render_littelfuse_1210l110_16wr',
    'electronic_connector_card_edge_0_8_mm_pitch_surface_mount_right_angle_52_pin_mini_pcie_te_connectivity_2041119_2': 'display_render_te_2041119_2',
    'electronic_connector_sim_card_surface_mount_6_pin_hinged_morethanall_scv_w2523xr_06_lf': 'display_render_scv_w2523xr_06_lf',
    'electronic_inductor_5_7_mm_x_5_2_mm_2_2_micro_henry_bourns_srp5030t_2r2m': 'display_render_srp5030t_2r2m',
    'electronic_display_oled_1_3_inch_128_x_64_pixel_white_30_pin_univision_semicon_ug_2864kswlg01': 'display_render_ug_2864kswlg01',
    'electronic_connector_terminal_block_5_mm_through_hole_2_pin_right_angle_latch_howder_ha_522_2p': 'display_render_howder_ha_522_2p',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_6_pin_male_samtec_tsm_106_01_l_sv': 'display_render_samtec_tsm_106_01_l_sv',
    'electronic_display_led_14_segment_4_digit_pink_common_anode_silsmart_jmf_4473bp3_59p6_8': 'display_render_silsmart_jmf_4473bp3',
    'electronic_led_plcc_4_rgb_common_anode_everlight_67_23_r6ghbhc_b01_2t': 'display_render_everlight_67_23',
    'electronic_connector_ss4_0_4_mm_pitch_surface_mount_20_pin_socket_3_5_mm_samtec_ss4_10_3_50_l_d_k_tr': 'display_render_samtec_ss4_10_3_50',
    'electronic_switch_dip_switch_surface_mount_spst_2_position_recessed_actuator_omron_a6h_2101': 'display_render_a6h_2101',
    'electronic_connector_nano_sim_surface_mount_6_pin_molex_104224_0820': 'display_render_molex_104224_0820',
    'electronic_connector_d_sub_de9_through_hole_right_angle_9_pin_plug_gold_norcomp_182_009_113r561': 'display_render_norcomp_182_009_113r561',
    'electronic_ic_sensor_infrared_receiver_minicast_3_vishay_tsop38238': 'display_render_vishay_tsop38238',
    'electronic_capacitor_6_8_mm_diameter_2_1_mm_tall_supercapacitor_220_milli_farad_3_3_volt_elna_dsk_3r3h224u_hl': 'display_render_elna_dsk_621_h',
    'electronic_connector_usb_b_through_hole_4_pin_right_angle_gold_4ucon_15765': 'display_render_4ucon_15765',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_6_pin_male_right_angle_sparkfun_prt_09015': 'display_render_prt_09015',
    'electronic_ic_rf_power_divider_0805_ttm_technologies_pd0922j5050s2hf': 'display_render_ttm_pd0922j5050s2hf',
    'electronic_transformer_signal_4_7_mm_x_3_22_mm_1_to_1_wurth_elektronik_74930030': 'display_render_wurth_74930030',
    'electronic_potentiometer_joystick_27_mm_10000_ohm_sparkfun_com_09032': 'display_render_sparkfun_com_09032',
    'electronic_antenna_chip_3_2_mm_x_1_6_mm_1_575_ghz_molex_2042830001': 'display_render_molex_2042830001',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_4_pin_male_right_angle_sparkfun_prt_12638': 'display_render_sparkfun_prt_12638',
    'electronic_capacitor_2_54_mm_pitch_ceramic_radial_470_nano_farad_50_volt_kemet_c315c474k5r5ta': 'display_render_kemet_c315c474k5r5ta',
    'electronic_connector_micro_usb_surface_mount_5_pin_vertical_plug_hirose_zx80_b_5sa_30': 'display_render_hirose_zx80_b_5sa_30',
    'electronic_switch_navigation_surface_mount_3_way_on_shine_il_1305': 'display_render_on_shine_il_1305',
    'electronic_potentiometer_slide_20_mm_10000_ohm_sparkfun_com_11620': 'display_render_sparkfun_com_11620',
    'electronic_connector_atx_5_08_mm_4_pin_through_hole_right_angle_4ucon_21596': 'display_render_4ucon_21596',
    'electronic_module_microcontroller_rp2040_raspberry_pi_sc0918': 'display_render_raspberry_pi_sc0918',
    'electronic_potentiometer_rotary_9_mm_10000_ohm_linear_vertical_electronics_china_r0902n_dd1_b10k_gp': 'display_render_ecc_r0902n_dd1',
    'electronic_connector_single_pair_ethernet_t1_industrial_2_pin_right_angle_ip20_harting_09452812810': 'display_render_harting_09452812810',
    'electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_4ucon_08780': 'display_render_4ucon_08780',
    'electronic_potentiometer_rotary_12_mm_10000_ohm_linear_vertical_dual_panasonic_evj_y81f30b14': 'display_render_evj_y81f30b14',
    'electronic_switch_tactile_surface_mount_shou_han_ts3625a': 'display_render_shou_han_ts3625a',
    'electronic_resistor_array_5_x_sip_bussed_330_ohm_6_pin_bourns_4606x_101_331lf': 'display_render_bourns_4606x_101_331lf',
    'electronic_capacitor_5_mm_diameter_11_mm_tall_electrolytic_1_micro_farad_50_volt_nichicon_ufg1h010mdm1td': 'display_render_ufg1h010mdm1td',
    'electronic_display_led_7_segment_1_digit_red_common_anode_young_sun_ysd_160ar4b_8': 'display_render_ysd_160ar4b_8',
    'electronic_connector_usb_a_through_hole_4_pin_right_angle_gold_shou_han_af_10_0_hc6_3': 'display_render_af_10_0_hc6_3',
    'electronic_display_led_bar_graph_5_segment_blue_common_anode_american_opto_plus_sma_b500lb_g_w': 'display_render_sma_b500lb_g_w',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_8_pin_male_samtec_tsm_108_01_l_sv': 'display_render_samtec_tsm_108_01_l_sv',
    'electronic_capacitor_8_mm_diameter_13_5_mm_tall_supercapacitor_1_farad_2_7_volt_eaton_hv0810_2r7105_r': 'display_render_eaton_hv0810_2r7105_r',
    'electronic_relay_solid_state_spst_no_zero_cross_3_to_15_volt_through_hole_te_connectivity_ssrf_240d25': 'display_render_te_ssrf_240d25',
    'electronic_capacitor_6_3_mm_diameter_5_4_mm_tall_electrolytic_10_micro_farad_25_volt_panasonic_eee1ea100np': 'display_render_panasonic_eee1ea100np',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_12_pin_socket_samtec_ssm_112_l_sv': 'display_render_samtec_ssm_112_l_sv',
    'electronic_resistor_sixth_watt_through_hole_330_ohm_yageo_cfr_12jt_52_330r': 'display_render_yageo_cfr12_330r',
    'electronic_capacitor_2_5_mm_pitch_ceramic_radial_1_micro_farad_25_volt_tdk_fg18x7r1e105krt00': 'display_render_tdk_fg18',
    'electronic_ic_optocoupler_logic_output_optocoupler_smdip_8_lite_on_6n137s_ta1_l': 'display_render_liteon_6n137s',
    'electronic_battery_holder_aaa_through_hole_clip_pair_keystone_electronics_82': 'display_render_keystone_82',
    'electronic_connector_terminal_block_5_mm_through_hole_4_pin_right_angle_latch_howder_ha_522_4p': 'display_render_ha_522_4p',
    'electronic_led_5050_rgb_independent_xinglight_xl_5050rgbc': 'display_render_xl_5050rgbc',
    'electronic_switch_tactile_through_hole_8_mm_soft_adafruit_3101': 'display_render_adafruit_3101',
    'electronic_led_5_mm_infrared_940nm_water_clear_everlight_ir333c_h0_l10': 'display_render_ir333c_h0_l10',
    'electronic_led_5_mm_infrared_940nm_blue_everlight_ir333_a': 'display_render_ir333_a',
    'electronic_ic_sensor_bipolar_hall_effect_switch_smini_5da_panasonic_an48840b_nl': 'display_render_an48840b',
    'electronic_connector_grove_2_mm_surface_mount_4_pin_vertical_boomele_hy_4p': 'display_render_hy_4p',
    'electronic_ic_sensor_gas_carbon_dioxide_lga_8_sensirion_stcc4_d_r3': 'display_render_stcc4',
    'electronic_module_rf_hoperf_rfm22b_433_s2': 'display_render_rfm22b433s2',
    'electronic_ic_rf_2_4_ghz_transceiver_qfn_24_ep_5x5_nordic_semiconductor_nrf2401ag': 'display_render_nrf2401ag',
    'electronic_buzzer_magnetic_passive_surface_mount_5_mm_4000_hz_same_sky_cmt_5023s_smt_tr': 'display_render_cmt5023s',
    'electronic_connector_terminal_block_4_mm_surface_mount_2_pin_right_angle_push_in_wago_2060_452_998_404': 'display_render_wago2060452',
    'electronic_led_3535_rgb_independent_cree_led_clx6f_fkc_ck1n1d1bb7d3d3': 'display_render_clx6f_fkc',
    'electronic_potentiometer_trimmer_surface_mount_200_kilo_ohm_bourns_tc33x_2_204e': 'display_render_tc33x_204',
    'electronic_switch_rotary_encoder_12_pulse_5_way_through_hole_adafruit_5001': 'display_render_adafruit_5001',
    'electronic_resistor_2512_0_015_ohm_milliohm_hollr2512_2w_15mr_1': 'display_render_hollr2512_15mr',
    'electronic_connector_usb_c_surface_mount_12_pin_right_angle_plug_xkb_connection_u261_121n_4bs2s': 'display_render_u261_121n',
    'electronic_motor_vibration_coin_10_mm_3_volt_yuesui_b1034_fl45_00_015': 'display_render_b1034_fl45_00_015',
    'electronic_inductor_5_mm_x_5_mm_1_micro_henry_tdk_vls5045ex_1r0n': 'display_render_vls5045ex_1r0n',
    'electronic_display_led_7_segment_4_digit_red_common_cathode_ata_ata8401arbj': 'display_render_ata8401arbj',
    'electronic_inductor_5_mm_x_5_mm_10_micro_henry_taiyo_yuden_nr5040t100m': 'display_render_nr5040t100m',
    'electronic_potentiometer_trimmer_through_hole_10_kilo_ohm_suntan_tsr_3386u_ey5_103_t': 'display_render_tsr_3386u_ey5_103_t',
    'electronic_led_plcc_2_red_reverse_mount_osram_ls_t77k_j1l2_1_0_2_r18_z': 'display_render_ls_t77k',
    'electronic_display_led_7_segment_4_digit_red_common_anode_young_sun_ysd_439ar6b_35': 'display_render_ysd_439ar6b_35',
    'electronic_switch_dip_switch_surface_mount_spst_2_position_recessed_actuator_omron_a6s_2101_h': 'display_render_a6s_2101_h',
    'electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_23_3_lory_semiconductor_lr7550_t': 'display_render_lr7550_t',
    'electronic_ic_audio_mono_class_d_amplifier_vson_8_ep_3x3_texas_instruments_tpa2005d1drbr': 'display_render_tpa2005d1drbr',
    'electronic_connector_usb_c_surface_mount_16_pin_right_angle_wurth_elektronik_629722000214': 'display_render_wr_com_629722000214',
    'electronic_connector_usb_a_through_hole_4_pin_right_angle_gold_shou_han_am90': 'display_render_am90',
    'electronic_display_tft_2_8_inch_240_x_320_pixel_50_pin_multi_inno_mi0283qt_11': 'display_render_mi0283qt_11',
    'electronic_connector_micro_usb_surface_mount_5_pin_right_angle_shou_han_microxnj': 'display_render_microxnj',
    'electronic_ic_sensor_pressure_smd_12_honeywell_mprls0025pa00001a': 'display_render_mprls0025pa00001a',
    'electronic_battery_holder_cr2032_through_hole_2_leg_keystone_electronics_3003': 'display_render_keystone_3003',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_40_pin_right_angle_bottom_contact_flip_lock_xunpu_fpc_05f_40ph20': 'display_render_xunpu_fpc_05f_40ph20',
    'electronic_inductor_4_8_mm_x_4_mm_1_micro_henry_bourns_srp4020_1r0m': 'display_render_srp4020_1r0m',
    'electronic_inductor_4_mm_x_4_mm_1_5_micro_henry_coilcraft_xfl4020_152mec': 'display_render_xfl4020_152mec',
    'electronic_ic_rf_power_splitter_combiner_xx211_mini_circuits_bp2g1_plus': 'display_render_bp2g1_plus',
    'electronic_connector_mikrobus_2_54_mm_pitch_surface_mount_vertical_16_pin_black_mikroelektronika_mikroe_5210': 'display_render_mikroe_5210',
    'electronic_inductor_11_7_mm_x_3_5_mm_100_micro_henry_coilcraft_ma5532_aed': 'display_render_ma5532_aed',
    'electronic_buzzer_magnetic_passive_through_hole_12_mm_2048_hz_cui_cem_1203_42': 'display_render_cem_1203_42',
    'electronic_transistor_to_220_mosfet_n_channel_enhancement_mode_60_volt_onsemi_fqp30n06l': 'display_render_fqp30n06l',
    'electronic_inductor_7_3_mm_x_6_6_mm_6_8_micro_henry_pulse_electronics_bmra000606306r8ma1': 'display_render_bmra00060630',
    'electronic_crystal_5032_surface_mount_4_pin_11_2896_mhz_12_pf_100_ohm_esr_txc_7b_11_2896maae_t': 'display_render_txc_7b',
    'electronic_led_plcc_6_rgb_independent_osram_ltrb_gfsf_abcb_qkyo': 'display_render_ltrb_gfsf',
    'electronic_led_3014_white_5700_kelvin_lumileds_l130_5780001400001': 'display_render_luxeon_3014',
    'electronic_oscillator_2012_surface_mount_4_pin_32_768_khz_1_5_to_3_63_volt_lvcmos_sitime_sit1533ai_h4_dcc_32_768e': 'display_render_sit1533',
    'electronic_switch_reed_spst_normally_open_through_hole_sparkfun_com_10601': 'display_render_reed_com_10601',
    'electronic_connector_card_edge_1_27_mm_pitch_surface_mount_right_angle_40_pin_micro_bit_yu_liang_mic127_140_001': 'display_render_mic127_140',
    'electronic_oscillator_3225_surface_mount_4_pin_24_mhz_3_3_volt_cmos_abracon_ase_24_000mhz_l_c_t': 'display_render_abracon_ase_24',
    'electronic_led_5_mm_green_right_angle_diffused_kingbright_wp1503cb_gd': 'display_render_wp1503cb_gd',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_24_pin_right_angle_bottom_contact_slide_lock_amphenol_sfv24r_1ste1hlf': 'display_render_sfv24r',
    'electronic_connector_usb_a_surface_mount_4_pin_right_angle_gold_4ucon_18666': 'display_render_usb_a_18666',
    'electronic_connector_nano_sim_surface_mount_6_pin_push_push_card_detect_mup_mup_c7801_2': 'display_render_mup_c7801_2',
    'electronic_led_5_mm_rgb_common_anode_piranha_diffused_fedy_fd_115trgb_a2': 'display_render_fd_115trgb_a2',
    'electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_kycon_stx_3100_5n': 'display_render_stx_3100_5n',
    'electronic_potentiometer_trimmer_surface_mount_100_kilo_ohm_bourns_tc33x_2_104e': 'display_render_tc33x_104',
    'electronic_connector_audio_jack_6_35_mm_trs_triple_switch_right_angle_sparkfun_com_11144': 'display_render_com_11144',
    'electronic_capacitor_10_mm_diameter_10_5_mm_tall_electrolytic_100_micro_farad_63_volt_nic_components_nace101m63v10x10_5tr13f': 'display_render_nace101m63',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_22_pin_vertical_single_sided_slide_lock_cvilux_cf20221v0r0_nh': 'display_render_cf20221v',
    'electronic_switch_tactile_through_hole_ck_pts645vh58_2_lfs': 'display_render_pts645vh58',
    'electronic_module_cellular_gsm_gprs_simcom_sim800l': 'display_render_sim800l',
    'electronic_crystal_5032_surface_mount_4_pin_8_mhz_18_pf_200_ohm_esr_abracon_abm3b_8_000mhz_b2_t': 'display_render_abracon_abm3b_8_000',
    'electronic_display_oled_0_91_inch_128_x_32_pixel_14_pin_univision_ug_2832hsweg02': 'display_render_ug_2832hsweg02',
    'electronic_sensor_ambient_light_photoresistor_5_mm_diameter_jchl_gl5528_10_20': 'display_render_jchl_gl5528',
    'electronic_display_lcd_16_x_2_character_rgb_backlight_18_pin_adafruit_398': 'display_render_adafruit_398',
    'electronic_display_tft_3_2_inch_240_x_320_pixel_50_pin_unknown_qc032tm50tp': 'display_render_qc032tm50tp',
    'electronic_crystal_dt_26_through_hole_2_pin_32_768_khz_12_5_pf_35000_ohm_esr_abracon_ab26t_32_768khz': 'display_render_abracon_ab26t',
    'electronic_transistor_sot_416fl_mosfet_p_channel_enhancement_mode_20_volt_100_milliamp_rohm_re1c001zptl': 'display_render_re1c001zptl',
    'electronic_connector_card_edge_1_27_mm_pitch_through_hole_right_angle_80_pin_micro_bit_valcon_vec_127_080_r': 'display_render_valcon_vec_127_080_r',
    'electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin_socket_harwin_m20_7830646': 'display_render_harwin_m20_7830646',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_4_pin_socket_samtec_ssm_104_l_sv': 'display_render_samtec_ssm_104_l_sv',
    'electronic_switch_tactile_surface_mount_ck_pts815sjg250smtrlfs': 'display_render_ck_pts815sjg250',
    'electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_3m_2908_05wb_mg': 'display_render_three_m_2908_05wb_mg',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_24_pin_right_angle_top_contact_stuffer_jushuo_afc07_s24eca_00': 'display_render_afc07_s24eca_00',
    'electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_12_pin_male_samtec_tsw_104_07_g_t': 'display_render_tsw_104_07_g_t',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_22_pin_right_angle_bottom_contact_flip_lock_xunpu_fpc_05f_22ph20': 'display_render_xunpu_fpc_05f_22ph20',
    'electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_24_pin_socket_samtec_ssw_108_01_g_t': 'display_render_samtec_ssw_108_01_g_t',
    'electronic_crystal_dt_38_through_hole_2_pin_32_768_khz_12_5_pf_30000_ohm_esr_abracon_ab38t_32_768khz': 'display_render_abracon_ab38t',
    'electronic_ic_sensor_imu_9_axis_qfn_24_invensense_icm_20948': 'display_render_icm_20948',
    'electronic_inductor_2_mm_x_1_6_mm_2_2_micro_henry_murata_lqm2mpn2r2ng0l': 'display_render_murata_lqm2mpn2r2ng0l',
    'electronic_switch_tactile_through_hole_wurth_elektronik_430476085716': 'display_render_wurth_430476085716',
    'electronic_battery_holder_aa_through_hole_single_clip_sparkfun_prt_07949': 'display_render_sparkfun_prt_07949',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_6_pin_socket_sparkfun_prt_11544': 'display_render_sparkfun_prt_11544',
    'electronic_ic_optocoupler_zero_cross_triac_driver_smdip_6_lite_on_moc3063s': 'display_render_lite_on_moc3063s',
    'electronic_potentiometer_rotary_16_mm_10000_ohm_linear_horizontal_taiwan_alpha_rv16af_20_20k_b10k_30h4': 'display_render_alpha_rv16af_20',
    'electronic_led_4020_side_view_rgb_ws2812b_worldsemi_ws2812b_4020_g1': 'display_render_ws2812b_4020_g1',
    'electronic_potentiometer_joystick_18_mm_10000_ohm_adafruit_2765': 'display_render_adafruit_2765',
    'electronic_ic_microcontroller_8_bit_avr_8_kb_flash_vqfn_20_microchip_attiny816_mnr': 'display_render_microchip_attiny816',
    'electronic_ic_sensor_infrared_receiver_smd_4_everlight_irm_h638t_tr2': 'display_render_everlight_irm_h638t_tr2',
    'electronic_connector_sim_card_surface_mount_6_pin_hinged_amphenol_c707_10m006_512_2': 'display_render_amphenol_c707_10m006_512_2',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_6_pin_with_posts_molex_71308_6106': 'display_render_molex_71308_6106',
    'electronic_connector_micro_sd_surface_mount_8_pin_push_pull_card_detect_molex_104031_0811': 'display_render_molex_104031_0811',
    'electronic_potentiometer_trimmer_4_mm_10000_ohm_bourns_3314j_1_103e': 'display_render_bourns_3314j_1_103e',
    'electronic_switch_slide_surface_mount_spdt_sparkfun_com_10860': 'display_render_kps1290',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_10_pin_socket_sparkfun_prt_27911': 'display_render_sparkfun_prt_27911',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_8_pin_socket_sparkfun_prt_11543': 'display_render_sparkfun_prt_11543',
    'electronic_module_wifi_espressif_esp32_wroom_32d_n4': 'display_render_esp32_wroom_32d_n4',
    'electronic_connector_keyboard_mx_compatible_surface_mount_2_pin_hot_swap_socket_kailh_cpg151101s11': 'display_render_kailh_cpg151101s11',
    'electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_4ucon_technology_15882': 'display_render_fourucon_15882',
    'electronic_switch_tactile_surface_mount_sparkfun_com_08720': 'display_render_sparkfun_com_08720',
    'electronic_ic_interface_usb_to_uart_qfn_28_silicon_labs_cp2103_gm': 'display_render_cp2103_gm',
    'electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi330': 'display_render_bmi330',
    'electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma456': 'display_render_bma456',
    'electronic_ic_sensor_ambient_light_uva_flicker_olga_6_ams_tsl25853p': 'display_render_tsl25853p',
    'electronic_ic_sensor_time_of_flight_distance_olga_12_ams_tmf8806_1a': 'display_render_tmf8806_1a',
    'electronic_ic_sensor_time_of_flight_distance_olga_12_ams_tmf8801_1b': 'display_render_tmf8801_1b',
    'electronic_ic_sensor_magnetometer_3_axis_tsop_6_infineon_tlv493da1b6htsa2': 'display_render_tlv493da1b6',
    'electronic_ic_interface_keypad_controller_wqfn_24_ep_texas_instruments_tca8418rtwr': 'display_render_tca8418rtwr',
    'electronic_sensor_tilt_optical_lga_6_rohm_rpi_1031': 'display_render_rpi_1031',
    'electronic_ic_sensor_accelerometer_qfn_16_nxp_mma8451qr1': 'display_render_mma8451qr1',
    'electronic_ic_sensor_accelerometer_lga_14_nxp_mma7455lr1': 'display_render_mma7455l',
    'electronic_transistor_hvmdip_4_mosfet_n_channel_enhancement_mode_100_volt_vishay_irfd110pbf': 'display_render_irfd110pbf',
    'electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_imu_3000': 'display_render_imu_3000',
    'electronic_ic_sensor_humidity_temperature_soic_8_honeywell_hih6131_021_001s': 'display_render_hih6131_021_001s',
    'electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_n_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aon3414': 'display_render_aon3414',
    'electronic_ic_sensor_accelerometer_lga_16_analog_devices_adxl362bccz_rl7': 'display_render_adxl362',
    'electronic_ic_sensor_accelerometer_lfcsp_16_ep_analog_devices_adxl337bcpz_rl': 'display_render_adxl337',
    'electronic_ic_sensor_time_of_flight_multizone_lga_16_stmicroelectronics_vl53l7cxv0gc_1': 'display_render_vl53l7cxv0gc_1',
    'electronic_ic_sensor_proximity_ambient_light_smd_10_vishay_vcnl4200': 'display_render_vcnl4200',
    'electronic_ic_logic_analog_switch_qfn_14_nexperia_74hc4066bq': 'display_render_nexperia_74hc4066bq',
    'electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_pull_te_connectivity_2041021_4': 'display_render_te_2041021_4',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_6_pin_right_angle_dual_contact_back_flip_hirose_fh34srj_6s_0_5sh_50': 'display_render_fh34srj_6s_0_5sh_50',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_40_pin_right_angle_top_contact_stuffer_te_connectivity_4_1734839_0': 'display_render_te_4_1734839_0',
    'electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_socket_3_mm_stack_hirose_df40hc_3_0_70ds_0_4v_51': 'display_render_df40hc_3_0_70ds_0_4v_51',
    'electronic_module_cellular_3g_simcom_sim5320a': 'display_render_sim5320a',
    'electronic_ic_interface_one_wire_gpio_tsoc_6_maxim_integrated_ds2413p_plus': 'display_render_ds2413p_plus',
    'electronic_transistor_to_220_mosfet_n_channel_enhancement_mode_30_volt_infineon_irlb8721pbf': 'display_render_irlb8721pbf',
    'electronic_ic_sensor_infrared_receiver_panhead_4_vishay_tsmp96000tt': 'display_render_tsmp96000tt',
    'electronic_ic_memory_psram_sop_8_ap_memory_aps6404l_3sqr_sn': 'display_render_aps6404l_3sqr_sn',
    'electronic_ic_converter_digital_to_analog_esop_10_ep_guestgood_gp8403_tc50_ew': 'display_render_gp8403_tc50_ew',
    'electronic_ic_power_management_linear_regulator_adjustable_to_252_2_onsemi_lm317mabdtg': 'display_render_lm317mabdtg',
    'electronic_transistor_to_92_bipolar_pnp_60_volt_600_milliamp_jiangsu_changjing_electronics_technology_co_ltd_mps2907a_range_200_300': 'display_render_mps2907a_range_200_300',
    'electronic_ic_microcontroller_arm_cortex_m4f_aqfn_73_ep_nordic_semiconductor_nrf52840_qiaa_r': 'display_render_nrf52840_qiaa_r',
    'electronic_ic_power_management_buck_boost_pwson_10_ep_texas_instruments_tps63060dscr': 'display_render_tps63060dscr',
    'electronic_ic_memory_hyperram_fbga_24_cypress_semiconductor_s70ks1281dpbhv020': 'display_render_s70ks1281dpbhv020',
    'electronic_ic_sensor_ambient_light_smd_4_sharp_ga1a1s202wp': 'display_render_ga1a1s202wp',
    'electronic_ic_sensor_humidity_temperature_dsbga_8_texas_instruments_hdc1008ypar': 'display_render_hdc1008ypar',
    'electronic_ic_interface_digital_potentiometer_tdfn_10_ep_maxim_integrated_ds1841n_plus': 'display_render_ds1841n_plus',
    'electronic_ic_sensor_magnetometer_lpcc_16_honeywell_hmc5883l_t': 'display_render_hmc5883l_t',
    'electronic_ic_sensor_infrared_temperature_dsbga_8_texas_instruments_tmp006aiyzfr': 'display_render_tmp006aiyzfr',
    'electronic_ic_sensor_air_quality_lga_9_sciosense_ens161_blgm': 'display_render_ens161_blgm',
    'electronic_ic_sensor_ambient_light_wsof_6_rohm_bh1750fvi_tr': 'display_render_bh1750fvi_tr',
    'electronic_ic_sensor_spectral_olga_8_ams_as7341_dlgm': 'display_render_as7341_dlgm',
    'electronic_ic_sensor_pressure_lga_10_bosch_sensortec_bmp580': 'display_render_bmp580',
    'electronic_ic_sensor_pressure_lga_7_bosch_sensortec_bmp183': 'display_render_bmp183',
    'electronic_ic_sensor_humidity_temperature_hlga_6_stmicroelectronics_hts221tr': 'display_render_hts221tr',
    'electronic_ic_sensor_pressure_cclga_10_stmicroelectronics_lps33wtr': 'display_render_lps33wtr',
    'electronic_ic_sensor_pressure_cclga_10_stmicroelectronics_lps35hwtr': 'display_render_lps35hwtr',
    'electronic_ic_sensor_accelerometer_magnetometer_qfn_16_nxp_fxos8700cqr1': 'display_render_fxos8700cqr1',
    'electronic_ic_sensor_gyroscope_qfn_24_nxp_fxas21002c': 'display_render_fxas21002c',
    'electronic_ic_sensor_magnetometer_lga_12_stmicroelectronics_lis2mdltr': 'display_render_lis2mdltr',
    'electronic_ic_sensor_accelerometer_magnetometer_lga_12_stmicroelectronics_lsm303agrtr': 'display_render_lsm303agrtr',
    'electronic_ic_sensor_imu_9_axis_qfn_24_invensense_mpu_9150': 'display_render_mpu_9150',
    'electronic_ic_interface_usb_to_dual_uart_qfn_24_silicon_labs_cp2105_f01_gmr': 'display_render_cp2105_f01_gmr',
    'electronic_ic_power_monitor_triple_channel_vqfn_16_texas_instruments_ina3221airgvr': 'display_render_ina3221airgvr',
    'electronic_ic_power_management_single_cell_charger_vqfn_16_texas_instruments_bq24074rgtr': 'display_render_bq24074rgtr',
    'electronic_ic_sensor_infrared_proximity_heimdall_4_vishay_tssp77038tr': 'display_render_tssp77038tr',
    'electronic_ic_sensor_spectral_visible_6_channel_lga_20_ams_osram_as7262_blgt': 'display_render_as7262_blgt',
    'electronic_ic_power_management_buck_converter_5_volt_vqfn_16_texas_instruments_tps62133rgtt': 'display_render_tps62133rgtt',
    'electronic_ic_microcontroller_avr_8_bit_udfn_8_microchip_attiny10_mahr': 'display_render_attiny10_mahr',
    'electronic_display_oled_0_95_inch_96_x_64_pixel_23_pin_univision_ug_9664hddag01': 'display_render_ug_9664hddag01',
    'electronic_display_oled_0_91_inch_128_x_32_pixel_15_pin_univision_ug_2832hsweg04': 'display_render_ug_2832hsweg04',
    'electronic_ic_sensor_imu_6_axis_qfn_24_invensense_mpu_6050': 'display_render_mpu_6050',
    'electronic_ic_sensor_imu_6_axis_qfn_24_invensense_mpu_6000': 'display_render_mpu_6000',
    'electronic_ic_sensor_imu_6_axis_qfn_24_invensense_icm_20649': 'display_render_icm_20649',
    'electronic_ic_microcontroller_8_bit_pic_qfn_16_microchip_technology_pic16f1455_i_ml': 'display_render_pic16f1455_i_ml',
    'electronic_antenna_chip_3_2_mm_x_1_6_mm_2_4_ghz_johanson_technology_2450at18b100e': 'display_render_2450at18b100e',
    'electronic_ic_sensor_pressure_lga_8_bosch_sensortec_bmp585': 'display_render_bmp585',
    'electronic_ic_microcontroller_8051_usb_qfn_16_wch_ch552p': 'display_render_ch552p',
    'electronic_ic_power_management_dual_output_converter_vqfn_24_texas_instruments_tps65131rger': 'display_render_tps65131rger',
    'electronic_ic_power_management_low_dropout_regulator_to_263_5_maxlinear_spx29302t5_l_tr': 'display_render_spx29302t5_l_tr',
    'electronic_module_dc_dc_converter_5_volt_1_amp_recom_power_r_78e5_0_1_0': 'display_render_r_78e5_0_1_0',
    'electronic_ic_driver_stepper_motor_qfn_28_ep_allegro_microsystems_a4988settr_t': 'display_render_a4988settr_t',
    'electronic_switch_slide_spdt_through_hole_shou_han_ss12d07vg5_087': 'display_render_ss12d07vg5_087',
    'electronic_ic_sensor_pressure_smd_8_te_connectivity_ms580314ba01_50': 'display_render_ms580314ba01_50',
    'electronic_ic_sensor_ultraviolet_olga_16_ams_osram_as7331_aqft': 'display_render_as7331_aqft',
    'electronic_module_bluetooth_low_energy_802_15_4_stmicroelectronics_stm32wb5mmgh6tr': 'display_render_stm32wb5mmgh6tr',
    'electronic_ic_power_management_ideal_diode_qfn_10_texas_instruments_lm73100rpwr': 'display_render_lm73100rpwr',
    'electronic_ic_sensor_ir_presence_receiver_belobog_8_vishay_tssp57038tt1': 'display_render_tssp57038tt1',
    'electronic_ic_sensor_ir_remote_receiver_belobog_8_vishay_tsop57238tt1': 'display_render_tsop57238tt1',
    'electronic_ic_interface_usb_switch_uqfn_10_texas_instruments_ts3usb30rswr': 'display_render_ts3usb30rswr',
    'electronic_ic_sensor_pressure_humidity_temperature_qfn_8_te_connectivity_ms860702ba01_50': 'display_render_ms860702ba01_50',
    'electronic_ic_memory_serial_eeprom_2_kilobit_ufdfpn_8_stmicroelectronics_m24c02_fmc6tg': 'display_render_m24c02_fmc6tg',
    'electronic_sensor_ambient_light_phototransistor_0805_everlight_pt17_21c_l41_tr8': 'display_render_pt17_21c_l41_tr8',
    'electronic_ic_memory_serial_flash_8_megabit_uson_8_macronix_mx25r8035fzuil0': 'display_render_mx25r8035fzuil0',
    'electronic_transistor_sot_666_mosfet_dual_n_p_channel_enhancement_mode_60_volt_50_volt_nexperia_nx1029x_115': 'display_render_nx1029x_115',
    'electronic_transistor_to_92_bipolar_npn_45_volt_200_milliamp_onsemi_mpsa18g': 'display_render_mpsa18g',
    'electronic_ic_interface_usb_to_i2c_spi_uart_vqfn_20_microchip_mcp2222_i_reb': 'display_render_mcp2222_i_reb',
    'electronic_ic_power_management_buck_boost_converter_3_3_volt_wson_10_texas_instruments_tps63031dskr': 'display_render_tps63031dskr',
    'electronic_inductor_2_mm_x_2_mm_1_5_micro_henry_taiyo_yuden_nrv2012t1r5ngf': 'display_render_nrv2012t1r5ngf',
    'electronic_ic_driver_dual_h_bridge_wqfn_16_texas_instruments_drv8411arter': 'display_render_drv8411arter',
    'electronic_inductor_4_mm_x_4_mm_4_7_micro_henry_yjycoin_ysmc0420v_4r7m': 'display_render_ysmc0420v_4r7m',
    'electronic_ic_logic_single_schmitt_trigger_inverter_sip_6_onsemi_nc7sz14l6x': 'display_render_nc7sz14l6x',
    'electronic_ferrite_bead_0805_1500_ohm_tdk_mmz2012y152bt000': 'display_render_mmz2012y152bt000',
    'electronic_connector_usb_a_through_hole_4_pin_right_angle_gold_te_connectivity_292303_1': 'display_render_te_292303_1',
    'electronic_ic_driver_dc_motor_pqfn_32_nxp_semiconductors_mc33926pnbr2': 'display_render_mc33926pnbr2',
    'electronic_ic_driver_stepper_motor_htssop_28_texas_instruments_drv8811pwpr': 'display_render_drv8811pwpr',
    'electronic_switch_tactile_surface_mount_te_connectivity_fsm2jmtr': 'display_render_fsm2jmtr',
    'electronic_transistor_microfet_2_mm_x_2_mm_6_mosfet_dual_n_channel_enhancement_mode_20_volt_onsemi_fdma1024nz': 'display_render_fdma1024nz',
    'electronic_ferrite_bead_0805_220_ohm_tdk_mpz2012s221at000': 'display_render_mpz2012s221at000',
    'electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_sht41_ad1b_r2': 'display_render_sht41_ad1b_r2',
    'electronic_ic_sensor_humidity_temperature_dfn_8_sensirion_sht30_dis_b2_5ks': 'display_render_sht30_dis_b2_5ks',
    'electronic_ic_sensor_uv_ambient_light_proximity_qfn_10_silicon_labs_si1145_a10_gmr': 'display_render_si1145_a10_gmr',
    'electronic_module_lora_915_mhz_hoperf_rfm95w_915s2': 'display_render_rfm95w_915s2',
    'electronic_ic_sensor_gyroscope_lga_16_stmicroelectronics_l3gd20tr': 'display_render_l3gd20tr',
    'electronic_ic_sensor_time_of_flight_ambient_light_lga_12_stmicroelectronics_vl6180xv0nr_1': 'display_render_vl6180xv0nr_1',
    'electronic_ic_sensor_ambient_light_dfn_6_ams_tsl25911fn': 'display_render_tsl25911fn',
    'electronic_ic_power_management_buck_module_qfn_20_monolithic_power_systems_mpm3610gqv_z': 'display_render_mpm3610gqv_z',
    'electronic_ic_converter_usb_to_serial_converter_qfn_48_ftdi_ft232hq_reel': 'display_render_ft232hq_reel',
    'electronic_ic_microcontroller_risc_v_qfn_104_espressif_esp32_p4nrw32x': 'display_render_esp32_p4nrw32x',
    'electronic_ic_sensor_ambient_light_smd_4_vishay_veml7700_tt': 'display_render_veml7700_tt',
    'electronic_ic_controller_resistive_touch_screen_qfn_16_stmicroelectronics_stmpe811qtr': 'display_render_stmpe811qtr',
    'electronic_ic_sensor_magnetometer_qfn_16_melexis_mlx90393slw_aba_011_re': 'display_render_mlx90393slw_aba_011_re',
    'electronic_ic_interface_usb_host_peripheral_tqfp_32_maxim_max3421eehj_plus': 'display_render_max3421eehj_plus',
    'electronic_module_wifi_texas_instruments_cc3000mod': 'display_render_cc3000mod',
    'electronic_ic_driver_led_matrix_qfn_60_issi_is31fl3741_qfls4_tr': 'display_render_is31fl3741_qfls4_tr',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_10_pin_right_angle_bottom_contact_flip_lock_molex_52892_1095': 'display_render_molex_52892_1095',
    'electronic_sensor_microphone_electret_9_7_mm_diameter_same_sky_cma_4544pf_w': 'display_render_cma_4544pf_w',
    'electronic_ic_power_management_boost_converter_adjustable_vqfn_16_texas_instruments_tps61030rsar': 'display_render_tps61030rsar',
    'electronic_sensor_microphone_analog_top_port_lga_4_knowles_spw2430hr5h_b': 'display_render_spw2430hr5h_b',
    'electronic_antenna_chip_8_mm_x_1_mm_2_4_ghz_johanson_technology_2500at44m0400e': 'display_render_2500at44m0400e',
    'electronic_ic_sensor_gas_concentration_qfn_12_sensirion_stc31_c_r3': 'display_render_stc31_c_r3',
    'electronic_ic_sensor_gas_voc_dfn_6_sensirion_sgp40_d_r4': 'display_render_sgp40_d_r4',
    'electronic_ic_sensor_gas_voc_dfn_6_sensirion_sgp30_2_5k': 'display_render_sgp30_2_5k',
    'electronic_ic_rf_ble_beacon_qfn_18_inplay_in100_q1_r_rc1i': 'display_render_in100_q1_r_rc1i',
    'electronic_ic_microcontroller_risc_v_fe310_qfn_48_sifive_fe310_g002': 'display_render_fe310_g002',
    'electronic_ic_sensor_spectral_14_channel_olga_8_ams_osram_as7343_dlgm': 'display_render_as7343_dlgm',
    'electronic_ic_sensor_lightning_mlpq_16_ams_as3935_bqft': 'display_render_as3935_bqft',
    'electronic_ic_driver_motor_3_phase_bldc_qfn_20_trinamic_tmc6300_la': 'display_render_tmc6300_la',
    'electronic_ic_sensor_temperature_udfn_6_stmicroelectronics_stts22htr': 'display_render_stts22htr',
    'electronic_ic_sensor_imu_9_axis_qfn_24_invensense_mpu_9250': 'display_render_mpu_9250',
    'electronic_ic_sensor_time_of_flight_multizone_lga_16_stmicroelectronics_vl53l5cxv0gc_1': 'display_render_vl53l5cxv0gc_1',
    'electronic_ic_sensor_uv_a_oplga_6_vishay_veml6070': 'display_render_veml6070',
    'electronic_ic_power_management_buck_boost_converter_vqfn_hr_15_texas_instruments_tps63070rnmr': 'display_render_tps63070rnmr',
    'electronic_module_bluetooth_low_energy_rf_digital_rfd77101': 'display_render_rfd77101',
    'electronic_ic_sensor_accelerometer_qfn_16_nxp_mma8452qr1': 'display_render_mma8452qr1',
    'electronic_ic_interface_can_controller_transceiver_qfn_28_microchip_mcp25625_e_ml': 'display_render_mcp25625_e_ml',
    'electronic_ic_sensor_pressure_cclga_7_stmicroelectronics_lps28dfwtr': 'display_render_lps28dfwtr',
    'electronic_ic_interface_usb_multiplexer_uqfn_10_texas_instruments_ts3usb221arser': 'display_render_ts3usb221arser',
    'electronic_ic_driver_led_16_channel_vqfn_32_texas_instruments_tlc5940rhbr': 'display_render_tlc5940rhbr',
    'electronic_ic_interface_dual_sp3t_qfn_12_stmicroelectronics_stg3856qtr': 'display_render_stg3856qtr',
    'electronic_ic_converter_thermocouple_mqfn_20_microchip_mcp9600_e_mx': 'display_render_mcp9600_e_mx',
    'electronic_ic_sensor_imu_6_axis_lga_14_stmicroelectronics_lsm6dsv16xtr': 'display_render_lsm6dsv16xtr',
    'electronic_module_lora_915_mhz_ebyte_e19_915m30s': 'display_render_e19_915m30s',
    'electronic_connector_rj45_8p8c_through_hole_right_angle_magnetics_gold_flash_ude_rb1_125bag1a': 'display_render_rb1_125bag1a',
    'electronic_sensor_pulse_oximetry_oesip_14_maxim_max30101efd_t': 'display_render_max30101efd_t',
    'electronic_ic_microcontroller_kinetis_kl02_huqfn_16_nxp_mkl02z32vfg4': 'display_render_mkl02z32vfg4',
    'electronic_sensor_motion_pir_low_profile_panasonic_ekmc4607112k': 'display_render_ekmc4607112k',
    'electronic_ic_microcontroller_psoc_5lp_qfn_68_infineon_cy8c5868lti_lp039': 'display_render_cy8c5868lti_lp039',
    'electronic_ic_microcontroller_imx_rt1062_mapbga_196_nxp_mimxrt1062dvj6b': 'display_render_mimxrt1062dvj6b',
    'electronic_led_midled_infrared_940_nm_osram_sfh_4641_z': 'display_render_sfh_4641_z',
    'electronic_ic_power_management_linear_voltage_regulator_5_volt_to_220_3_texas_instruments_lm7805ct_nopb': 'display_render_lm7805ct_nopb',
    'electronic_ic_sensor_color_light_dfn_6_ams_tcs34725fn': 'display_render_tcs34725fn',
    'electronic_inductor_5_mm_x_5_mm_6_8_micro_henry_tdk_vlc5045t_6r8m': 'display_render_vlc5045t_6r8m',
    'electronic_inductor_1008_3_3_micro_henry_murata_dfe252012f_3r3m_p2': 'display_render_dfe252012f_3r3m_p2',
    'electronic_inductor_3_7_mm_x_3_5_mm_2_2_micro_henry_tdk_vlf4012at_2r2m1r5': 'display_render_vlf4012at_2r2m1r5',
    'electronic_inductor_5_mm_x_5_mm_6_8_micro_henry_taiyo_yuden_nr5040t6r8m': 'display_render_nr5040t6r8m',
    'electronic_ic_power_management_boost_converter_adjustable_vqfn_16_texas_instruments_tps61090rsar': 'display_render_tps61090rsar',
    'electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_p_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aonr21307': 'display_render_aonr21307',
    'electronic_module_wifi_renesas_da16200mod_aac4wa32': 'display_render_da16200mod_aac4wa32',
    'electronic_fuse_1812_resettable_2_5_amp_16_volt_bourns_mf_msmf250_16x_2': 'display_render_bourns_msmf250',
    'electronic_ic_power_management_efuse_wson_8_texas_instruments_tps259573dsgr': 'display_render_ti_tps259573dsgr',
    'electronic_ic_sensor_inertial_measurement_unit_9_axis_lga_24_stmicroelectronics_lsm9ds0tr': 'display_render_st_lsm9ds0tr',
    'electronic_crystal_3225_surface_mount_4_pin_12_288_mhz_10_pf_80_ohm_esr_abracon_abm8g_12_288mhz_4y_t3': 'display_render_abracon_abm8g_12288',
    'electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_shtc3_tr_2_5ks': 'display_render_sensirion_shtc3',
    'electronic_ic_sensor_humidity_temperature_dfn_6_te_connectivity_hpp845e131r1': 'display_render_te_htu21df',
    'electronic_ic_driver_led_matrix_qfn_28_issi_is31fl3731_qfls2_tr': 'display_render_issi_is31fl3731_qfls2_tr',
    'electronic_ic_microcontroller_psoc_4100s_qfn_32_infineon_cy8c4146lqi_s422': 'display_render_psoc_cy8c4146lqi_s422',
    'electronic_led_3528_rgb_common_cathode_sunled_xzm2crkm2dgfbb45sccb': 'display_render_sunled_3528',
    'electronic_inductor_cr54_surface_mount_47_micro_henry_sumida_cr54np_470lc': 'display_render_sumida_cr54np_470lc',
    'electronic_ic_interface_usb_to_uart_qfn_24_silicon_labs_cp2102n_a02_gqfn24r': 'display_render_cp2102n_a02_gqfn24r',
    'electronic_connector_test_point_surface_mount_compact_silver_plated_keystone_electronics_5016': 'display_render_keystone_5016',
    'electronic_crystal_8038_surface_mount_4_pin_32_768_khz_12_5_pf_50000_ohm_esr_abracon_abs25_32_768khz_t': 'display_render_abracon_abs25',
    'electronic_ic_sensor_inertial_measurement_unit_6_axis_lga_14_stmicroelectronics_lsm6dsoxtr': 'display_render_st_lsm6dsoxtr',
    'electronic_ic_power_management_battery_charger_ic_dfn_10_microchip_mcp73833t_ami_mf': 'display_render_mcp73833t_ami_mf',
    'electronic_module_bluetooth_low_energy_nrf52840_raytac_mdbt50q_1mv2': 'display_render_raytac_mdbt50q_1mv2',
    'electronic_display_tft_1_54_inch_240_x_240_pixel_22_pin_qin_tang_sheng_shi_qt154h2201': 'display_render_qt154h2201',
    'electronic_ic_sensor_magnetometer_3_axis_lga_12_stmicroelectronics_lis3mdltr': 'display_render_st_lis3mdltr',
    'electronic_switch_keyboard_mx_compatible_linear_red_kailh_cpg1511f01s04_1': 'display_render_kailh_cpg1511f01s04_1',
    'electronic_potentiometer_trimmer_3_mm_10000_ohm_bourns_3303w_4_103e': 'display_render_bourns_3303w_4_103e',
    'electronic_connector_header_2_mm_pitch_surface_mount_single_row_10_pin_socket_sullins_nppn101bfld_rc': 'display_render_nppn101bfld_rc',
    'electronic_module_gnss_rtk_u_blox_zed_f9p_02b': 'display_render_zed_f9p_02b',
    'electronic_connector_hdmi_type_a_surface_mount_19_pin_right_angle_gold_molex_47151_0001': 'display_render_molex_47151_0001',
    'electronic_battery_holder_cr2032_surface_mount_4_leg_sparkfun_prt_11892': 'display_render_prt_11892',
    'electronic_module_gps_globaltop_fgpmmopa6h': 'display_render_fgpmmopa6h',
    'electronic_crystal_2520_surface_mount_4_pin_12_mhz_12_pf_120_ohm_esr_yajingxin_txm12m0004252fbceo00t': 'display_render_txm12m0004252fbceo00t',
    'electronic_crystal_3225_surface_mount_4_pin_26_mhz_10_pf_50_ohm_esr_yxc_crystal_oscillators_x322526mmb4si': 'display_render_x322526mmb4si',
    'electronic_crystal_2016_surface_mount_4_pin_24_mhz_10_pf_100_ohm_esr_yxc_crystal_oscillators_x201624mmb4si': 'display_render_x201624mmb4si',
    'electronic_crystal_2016_surface_mount_4_pin_40_mhz_10_pf_40_ohm_esr_raltron_r2016_40_000_10_f_1010_tr_ns1': 'display_render_r2016_40_000_10_f_1010_tr_ns1',
    'electronic_crystal_2016_surface_mount_4_pin_25_mhz_12_pf_100_ohm_esr_yxc_crystal_oscillators_x201625mob4si': 'display_render_x201625mob4si',
    'electronic_crystal_2016_surface_mount_4_pin_32_mhz_10_pf_80_ohm_esr_yxc_crystal_oscillators_x201632mmb4si': 'display_render_x201632mmb4si',
    'electronic_buzzer_magnetic_passive_surface_mount_7_5_mm_2700_hz_jiangsu_huawha_mlt_7525': 'display_render_mlt_7525',
    'electronic_module_bluetooth_low_energy_sparkfun_wrl_15484': 'display_render_artemis_wrl_15484',
    'electronic_crystal_5032_surface_mount_4_pin_12_mhz_18_pf_70_ohm_esr_abracon_abm3b_12_000mhz_b2_t': 'display_render_abracon_abm3b_12_000',
    'electronic_crystal_5032_surface_mount_4_pin_12_288_mhz_18_pf_70_ohm_esr_abracon_abm3b_12_288mhz_b2_t': 'display_render_abracon_abm3b_12_288',
    'electronic_crystal_5032_surface_mount_4_pin_16_mhz_18_pf_50_ohm_esr_abracon_abm3b_16_000mhz_b2_t': 'display_render_abracon_abm3b_16_000',
    'electronic_connector_m_2_0_5_mm_pitch_surface_mount_67_pin_right_angle_key_e_4_2_mm_height_gold_te_connectivity_2199230_4': 'display_render_te_2199230_4',
    'electronic_led_2020_rgb_ws2812b_worldsemi_ws2812b_2020_v6': 'display_render_ws2812b_2020_v6',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_18_pin_right_angle_bottom_contact_flip_lock_xunpu_fpc_05f_18ph20': 'display_render_xunpu_fpc_05f_18ph20',
    'electronic_inductor_4_mm_x_4_mm_10_micro_henry_taiyo_yuden_nr4018t100m': 'display_render_nr4018t100m',
    'electronic_inductor_1008_10_micro_henry_sunlord_mpl2520s100mwt': 'display_render_mpl2520s100mwt',
    'electronic_connector_micro_usb_surface_mount_5_pin_right_angle_amphenol_fci_10103594_0001lf': 'display_render_amphenol_10103594',
    'electronic_ic_sensor_humidity_temperature_dfn_8_sensirion_sht31_dis_b2_5ks': 'display_render_sht31_dis_b2_5ks',
    'electronic_diode_schottky_powerdi_5_diodes_incorporated_pds560_13': 'display_render_pds560_13',
    'electronic_sensor_infrared_thermal_array_32_x_24_pixel_to_39_melexis_mlx90640esf_baa_000_tu': 'display_render_mlx90640_baa',
    'electronic_sensor_gas_metal_oxide_surface_mount_sgx_sensortech_mics_5524': 'display_render_sgx_mics_5524',
    'electronic_ic_sensor_rtd_converter_tqfn_20_analog_devices_max31865atp_plus': 'display_render_max31865atp',
    'electronic_ic_sensor_thermocouple_converter_type_k_tdfn_10_analog_devices_max31850katb_plus': 'display_render_max31850katb',
    'electronic_ic_interface_i2c_address_translator_dfn_10_analog_devices_ltc4316idd_pbf': 'display_render_ltc4316idd',
    'electronic_ic_power_management_linear_voltage_regulator_adjustable_to_263_3_stmicroelectronics_ld1085d2m_r': 'display_render_ld1085d2m_r',
    'electronic_ic_sensor_rgb_light_odfn_6_renesas_isl29125iroz_t7': 'display_render_isl29125iroz_t7',
    'electronic_module_compass_lcc_36_honeywell_hmc6343': 'display_render_honeywell_hmc6343',
    'electronic_ic_driver_piezo_sounder_wqfn_12_ep_diodes_incorporated_pam8904egpr': 'display_render_pam8904egpr',
    'electronic_sensor_ultraviolet_photodiode_surface_mount_genicom_guva_s12sd': 'display_render_guva_s12sd',
    'electronic_display_led_matrix_8_x_8_pixel_red_row_anode_16_pin_betlux_bl_m15b883uhr_11': 'display_render_betlux_bl_m15b883',
    'electronic_ic_driver_stepper_motor_qfn_28_ep_allegro_microsystems_a4983settr_t': 'display_render_a4983settr_t',
    'electronic_diode_schottky_sod_123w_nexperia_pmeg4010er_115': 'display_render_pmeg4010er_115',
    'electronic_ic_interface_io_expander_8_bit_vqfn_20_texas_instruments_pcf8574rgyr': 'display_render_pcf8574rgyr',
    'electronic_ic_sensor_pressure_lga_8_nxp_mpl115a2t1': 'display_render_mpl115a2t1',
    'electronic_ic_power_management_linear_regulator_adjustable_to_220_3_onsemi_lm317tg': 'display_render_lm317tg',
    'electronic_ic_sensor_humidity_smd_3_honeywell_hih_4030_001': 'display_render_hih4030_001',
    'electronic_module_gnss_cdtop_pa1010d': 'display_render_cdtop_pa1010d',
    'electronic_sensor_ambient_light_phototransistor_reverse_mount_everlight_pt26_21c_tr8': 'display_render_pt26_21c_tr8',
    'electronic_ic_sensor_ambient_light_utdfn_opto_6_maxim_integrated_max44009edt': 'display_render_max44009edt',
    'electronic_ic_sensor_accelerometer_magnetometer_lga_28_stmicroelectronics_lsm303dlmtr': 'display_render_lsm303dlmtr',
    'electronic_inductor_1210_15_micro_henry_taiyo_yuden_brl3225t150k': 'display_render_brl3225t150k',
    'electronic_fuse_2920_resettable_5_amp_30_volt_lute_2920l500_30gr': 'display_render_lute_2920l500_30gr',
    'electronic_module_gps_skytraq_venus638flpx_l': 'display_render_skytraq_venus638flpx_l',
    'electronic_sensor_microphone_digital_pdm_top_port_lga_8_knowles_spk0415hm4h_b': 'display_render_knowles_spk0415',
    'electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_knowles_sph0645lm4h_b': 'display_render_knowles_sph0645',
    'electronic_ic_microcontroller_8_bit_avr_radio_qfn_64_microchip_atmega128rfa1_zu': 'display_render_atmega128rfa1_zu',
    'electronic_switch_rotary_encoder_24_pulse_rgb_push_button_through_hole_top_up_ec12plrgbsdvbf_d_25k_24_24c_8ru_r': 'display_render_top_up_ec12plrgb',
    'electronic_display_oled_1_3_inch_64_x_128_pixel_white_13_pin_zhongjingyuan_zjy_6428tswog01': 'display_render_zjy_6428tswog01',
    'electronic_sensor_geiger_mueller_tube_end_window_lnd_712': 'display_render_lnd_712',
    'electronic_display_oled_1_3_inch_128_x_64_pixel_white_16_pin_zhongjingyuan_zjy130_2864kswlg22': 'display_render_zjy130_2864kswlg22',
    'electronic_display_oled_1_12_inch_128_x_128_pixel_white_22_pin_wisechip_ug_2828tswig01': 'display_render_ug_2828tswig01',
    'electronic_display_tft_5_inch_800_x_480_pixel_40_pin_on_tat_industrial_company_kd50g21_40nt_a1': 'display_render_kd50g21_40nt_a1',
    'electronic_module_bluetooth_low_energy_nrf51822_raytac_mdbt40_256rv3': 'display_render_mdbt40_256rv3',
    'electronic_display_tft_1_28_inch_240_x_240_pixel_round_12_pin_zhongjingyuan_zjy128r_ig01': 'display_render_zjy128r_ig01',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_50_pin_right_angle_top_contact_stuffer_amphenol_fci_62684_502100alf': 'display_render_fci_62684_50',
    'electronic_display_tft_1_47_inch_172_x_320_pixel_12_pin_lmt_display_lmt147zjy12': 'display_render_lmt147zjy12',
    'electronic_antenna_chip_7_mm_x_1_56_mm_1_575_ghz_pulse_electronics_w3062a': 'display_render_pulse_w3062a',
    'electronic_ic_interface_io_expander_16_bit_qfn_28_semtech_sx1509iultrt': 'display_render_semtech_sx1509',
    'electronic_ic_clock_management_real_time_clock_son_8_micro_crystal_rv_3028_c7_32_768khz_1ppm_ta_qc': 'display_render_rv3028c7',
    'electronic_relay_power_spdt_non_latching_5_volt_through_hole_shaanxi_qunli_jqx_15f_005_1z1': 'display_render_qunli_jqx15f',
    'electronic_module_wifi_electric_imp_imp002_s': 'display_render_imp002_s',
    'electronic_transistor_to_252_mosfet_n_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aod514': 'display_render_aod514',
    'electronic_ic_microcontroller_32_bit_dual_core_qfn_60_raspberry_pi_rp2350a': 'display_render_rp2350a',
    'electronic_module_bluetooth_low_energy_802_15_4_silicon_labs_mgm240pb32vna3': 'display_render_mgm240pb32vna3',
    'electronic_module_gnss_u_blox_max_m10s_00b': 'display_render_max_m10s_00b',
    'electronic_ic_optocoupler_schmitt_trigger_smdip_6_onsemi_h11l1sm': 'display_render_h11l1sm',
    'electronic_speaker_through_hole_15_mm_8_ohm_same_sky_cvs_1508': 'display_render_cvs_1508',
    'electronic_module_wifi_bluetooth_azurewave_aw_cu488': 'display_render_aw_cu488',
    'electronic_ic_sensor_accelerometer_lfcsp_32_ep_analog_devices_adxl313wacpz_rl7': 'display_render_adxl313wacpz',
    'electronic_ic_sensor_time_of_flight_olga_12_stmicroelectronics_vl53l4cdv0dh_1': 'display_render_vl53l4cd',
    'electronic_ic_sensor_infrared_temperature_sfn_5_melexis_mlx90632sld_dcb_000_re': 'display_render_mlx90632sld_dcb',
    'electronic_module_cellular_gsm_gprs_gps_zte_mg2639_v3': 'display_render_zte_mg2639_v3',
    'electronic_ic_sensor_optical_particle_olga_14_maxim_integrated_max30105efd_plus_t': 'display_render_max30105efd',
    'electronic_module_dc_dc_converter_5_volt_3_amp_mornsun_urb2405ymd_15wr3': 'display_render_mornsun_urb2405ymd',
    'electronic_ic_driver_stepper_motor_qfn_28_ep_trinamic_tmc2209_la': 'display_render_trinamic_tmc2209_la',
    'electronic_ic_interface_usb_switch_uqfn_10_toshiba_tc7usb40mu_lf': 'display_render_tc7usb40mu_lf',
    'electronic_module_cellular_lte_cat_1_u_blox_lara_r6001d_01b': 'display_render_lara_r6001d_01b',
    'electronic_diode_zener_smini2_f5_b_panasonic_dz2j160m0l': 'display_render_dz2j160m0l',
    'electronic_module_bluetooth_low_energy_renesas_da14531mod_00f01002': 'display_render_da14531mod_00f01002',
    'electronic_potentiometer_trimmer_4_mm_200_ohm_bourns_3314j_1_201e': 'display_render_bourns_3314j_1_201e',
    'electronic_potentiometer_trimmer_4_mm_100000_ohm_bourns_3314j_1_104e': 'display_render_bourns_3314j_1_104e',
    'electronic_ic_sensor_proximity_ambient_light_qfn_8_vishay_vcnl4030x01_gs08': 'display_render_vcnl4030x01_gs08',
    'electronic_module_cellular_lte_cat_m1_nb1_u_blox_sara_r410m_02b': 'display_render_sara_r410m_02b',
    'electronic_antenna_chip_40_mm_x_5_mm_lte_molex_1462000001': 'display_render_molex_1462000001',
    'electronic_ic_sensor_proximity_ambient_light_smd_8_vishay_vcnl4040m3oe': 'display_render_vcnl4040m3oe',
    'electronic_ic_sensor_proximity_ambient_light_vdfn_10_vishay_vcnl4020_gs08': 'display_render_vcnl4020_gs08',
    'electronic_sensor_reflective_phototransistor_through_hole_vishay_tcrt1000': 'display_render_tcrt1000',
    'electronic_ic_sensor_infrared_presence_olga_10_stmicroelectronics_sths34pf80tr': 'display_render_sths34pf80tr',
    'electronic_potentiometer_rotary_9_mm_10000_ohm_linear_vertical_alps_alpine_rk09k1130d62': 'display_render_rk09k1130d62',
    'electronic_ic_sensor_hub_biometric_wlp_16_maxim_integrated_max32664gwea_plus': 'display_render_max32664gwea',
    'electronic_module_wifi_espressif_esp32_s2_wroom': 'display_render_esp32_s2_wroom',
    'electronic_module_wifi_espressif_esp32_wroom_32ue_n16': 'display_render_esp32_wroom_32ue_n16',
    'electronic_ic_microcontroller_8_bit_avr_16_kb_flash_vqfn_20_microchip_attiny1616_mnr': 'display_render_microchip_attiny1616',
    'electronic_ic_interface_usb_2_0_flash_card_reader_qfn_36_microchip_usb2241_aezg_04': 'display_render_microchip_usb2241',
    'electronic_ic_sensor_gas_carbon_dioxide_lg_mlga_14_1_infineon_pasco2v01buma1': 'display_render_infineon_pasco2v01',
    'electronic_ic_converter_analog_to_digital_24_bit_wqfn_16_texas_instruments_ads122c04irter': 'display_render_ads122c04irter',
    'electronic_display_oled_1_51_inch_128_x_56_pixel_light_blue_transparent_24_pin_wisechip_ug_2856klbag01': 'display_render_ug_2856klbag01',
    'electronic_ic_driver_haptic_qfn_12_renesas_da7280_00fv2': 'display_render_renesas_da7280',
    'electronic_led_0606_red_green_independent_clear_lite_on_ltst_c195kgjrkt': 'display_render_lite_on_ltst_c195kgjrkt',
    'electronic_ic_microcontroller_arm_cortex_m4_bga_120_silicon_labs_efm32gg12b410f1024gl120_a': 'display_render_efm32gg12b410',
    'electronic_connector_din_5_pin_180_degree_through_hole_right_angle_same_sky_sds_50j': 'display_render_same_sky_sds_50j',
    'electronic_display_led_bar_graph_12_segment_red_green_common_cathode_lucky_light_kwl_r1230cdugb': 'display_render_kwl_r1230cdugb',
    'electronic_led_5_mm_infrared_940nm_blue_gray_vishay_tsal6100': 'display_render_vishay_tsal6100',
    'electronic_relay_power_spdt_non_latching_5_volt_through_hole_zhejiang_dongya_jzc_11f_05vdc_1z': 'display_render_dongya_jzc_11f',
    'electronic_switch_rotary_through_hole_1_pole_10_position_taiwan_alpha_sr2512f_0110_16f2b_c9_s_k': 'display_render_alpha_sr2512f_0110',
    'electronic_connector_atx_4_2_mm_24_pin_through_hole_right_angle_sparkfun_prt_09498': 'display_render_sparkfun_prt_09498',
    'electronic_module_wifi_espressif_esp32_c6_mini_1_n4': 'display_render_esp32_c6_mini_1_n4',
    'electronic_ic_sensor_proximity_ambient_light_llp_12_vishay_vcnl4000_gs08': 'display_render_vcnl4000',
    'electronic_display_oled_1_27_inch_128_x_96_pixel_rgb_30_pin_wisechip_ug_2896gdeaf11': 'display_render_ug_2896gdeaf11',
    'electronic_display_oled_1_5_inch_128_x_128_pixel_rgb_30_pin_univision_ug_2828gdedf11': 'display_render_ug_2828gdedf11',
    'electronic_display_tft_0_9_inch_80_x_160_pixel_13_pin_xinjing_xj0_9tft_13pin': 'display_render_xj09tft',
    'electronic_inductor_5_mm_x_5_mm_15_micro_henry_taiyo_yuden_nr5040t150m': 'display_render_nr5040t150m',
    'electronic_antenna_chip_3_2_mm_x_1_6_mm_1_575_ghz_pulse_electronics_w3011': 'display_render_pulse_w3011',
    'electronic_ic_sensor_time_of_flight_multizone_olga_12_ams_tmf8821_1a': 'display_render_tmf8821_1a',
    'electronic_ic_sensor_time_of_flight_multizone_olga_12_ams_tmf8820_1a': 'display_render_tmf8820_1a',
    'electronic_module_wifi_bluetooth_u_blox_nina_w102_01b': 'display_render_nina_w102_01b',
    'electronic_module_gnss_u_blox_zoe_m8q_0': 'display_render_zoe_m8q_0',
    'electronic_inductor_6_mm_x_6_mm_33_micro_henry_bourns_srn6045_330m': 'display_render_srn6045_330m',
    'electronic_potentiometer_slide_30_mm_10000_ohm_sparkfun_com_11621': 'display_render_sparkfun_com_11621',
    'electronic_switch_tactile_surface_mount_e_switch_tl3300cf160q': 'display_render_tl3300cf160q',
    'electronic_module_wifi_espressif_esp32_s2_mini_1_n4r2': 'display_render_esp32_s2_mini_1_n4r2',
    'electronic_module_bluetooth_class_1_microchip_rn41_i_rm': 'display_render_rn41_i_rm',
    'electronic_led_3020_white_3800_to_4500_kelvin_everlight_45_21_lk2c_b38452c4cb2_2t': 'display_render_everlight_45_21',
    'electronic_ic_optocoupler_single_high_gain_smdip_8_onsemi_6n138sm': 'display_render_onsemi_6n138sm',
    'electronic_module_gnss_rtk_u_blox_zed_f9r_01b': 'display_render_zed_f9r_01b',
    'electronic_module_power_over_ethernet_5_volt_silvertel_ag9905m': 'display_render_ag9905m',
    'electronic_display_tft_2_4_inch_240_x_320_pixel_50_pin_unknown_yx240qv29_t': 'display_render_yx240qv29_t',
    'electronic_connector_fpc_1_mm_pitch_surface_mount_6_pin_right_angle_top_contact_lif_wurth_elektronik_686106188622': 'display_render_we_686106188622',
    'electronic_inductor_1008_4_7_micro_henry_tdk_tfm252012alma4r7mtaa': 'display_render_tfm252012alma4r7mtaa',
    'electronic_potentiometer_trimmer_3_mm_10000_ohm_nidec_components_st_32eta103': 'display_render_st_32eta103',
    'electronic_connector_rj45_8p8c_through_hole_right_angle_poe_hanrun_hr861153c': 'display_render_hr861153c',
    'electronic_connector_nano_sim_surface_mount_6_pin_wurth_elektronik_693043020611': 'display_render_we_693043020611',
    'electronic_connector_rp_sma_edge_mount_sparkfun_wrl_00592': 'display_render_wrl_00592',
    'electronic_inductor_4_mm_x_4_mm_4_7_micro_henry_nic_components_npis43ls4r7mtrf': 'display_render_npis43ls',
    'electronic_switch_tactile_through_hole_12_mm_illuminated_red_sparkfun_com_10442': 'display_render_sparkfun_com_10442',
    'electronic_diode_schottky_do_41_onsemi_1n5817rlg': 'display_render_onsemi_1n5817rlg',
    'electronic_connector_rj45_8p8c_through_hole_vertical_on_shore_technology_pj012_8p8c1': 'display_render_pj012_8p8c1',
    'electronic_ic_logic_single_schmitt_trigger_inverter_udfn_6_onsemi_nc7sz14fhx': 'display_render_nc7sz14fhx',
    'electronic_ferrite_bead_0603_470_ohm_murata_blm18pg471sn1d': 'display_render_blm18pg471sn1d',
    'electronic_display_tft_1_8_inch_128_x_160_pixel_14_pin_truly_semiconductors_jd_t18003_t01': 'display_render_jd_t18003_t01',
    'electronic_module_gnss_u_blox_neo_d9s_00b': 'display_render_neo_d9s_00b',
    'electronic_switch_tactile_surface_mount_5_way_alps_alpine_skqudbe010': 'display_render_skqudbe010',
    'electronic_module_gnss_u_blox_neo_m9n_00b': 'display_render_neo_m9n_00b',
    'electronic_ic_optocoupler_dual_high_gain_soic_8_broadcom_hcpl_073l_500e': 'display_render_hcpl_073l',
    'electronic_switch_tactile_surface_mount_5_way_sparkfun_com_10063': 'display_render_sparkfun_com_10063',
    'electronic_inductor_5_mm_x_5_mm_3_9_micro_henry_wurth_elektronik_74404052039': 'display_render_we_lqs_5020_3r9',
    'electronic_inductor_4_mm_x_4_mm_2_2_micro_henry_vishay_dale_ifsc1515aher2r2m01': 'display_render_ifsc1515ah',
    'electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_3_pin_socket_right_angle_sparkfun_prt_26992': 'display_render_sparkfun_prt_26992',
    'electronic_display_tft_1_3_inch_240_x_240_pixel_24_pin_zhongjingyuan_zjy133t_if05': 'display_render_zjy133t_if05',
    'electronic_display_tft_1_14_inch_135_x_240_pixel_13_pin_zhongjingyuan_zjy114ips': 'display_render_zjy114ips',
    'electronic_display_oled_0_66_inch_64_x_48_pixel_blue_28_pin_eastrising_er_oled0_66_1b': 'display_render_er_oled0_66_1b',
    'electronic_battery_coin_cell_4_8_mm_seiko_instruments_ms421r_iv03e': 'display_render_ms421r_iv03e',
    'electronic_connector_rj45_8p8c_through_hole_right_angle_sparkfun_prt_00643': 'display_render_sparkfun_prt_00643',
    'electronic_capacitor_array_4_x_0603_33_pico_farad_8_pin_kyocera_avx_w3a45a330kat2a': 'display_render_w3a45a330kat2a',
    'electronic_capacitor_array_4_x_0603_10_pico_farad_8_pin_kyocera_avx_w3a45a100kat2a': 'display_render_w3a45a100kat2a',
    'electronic_connector_fpc_0_5_mm_pitch_surface_mount_12_pin_right_angle_dual_contact_back_flip_hirose_fh34srj_12s_0_5sh_50': 'display_render_fh34srj_12s_0_5sh_50',
    'electronic_capacitor_2_54_mm_pitch_ceramic_radial_100_nano_farad_50_volt_kemet_c315c104m5u5ta': 'display_render_kemet_c315c104m5u5ta',
    'electronic_connector_rj12_6p6c_through_hole_right_angle_sparkfun_prt_00132': 'display_render_sparkfun_prt_00132',
    'electronic_buzzer_magnetic_passive_surface_mount_9_mm_2730_hz_same_sky_cbt_09427_smt_tr': 'display_render_cbt_09427_smt_tr',
    'electronic_switch_tactile_surface_mount_sparkfun_com_12992': 'display_render_sparkfun_com_12992',
    'electronic_ferrite_bead_0603_30_ohm_tdk_mpz1608d300bta00': 'display_render_mpz1608d300bta00',
    'electronic_connector_micro_usb_surface_mount_5_pin_right_angle_amphenol_fci_10104111_0001lf': 'display_render_amphenol_10104111',
    'electronic_connector_poke_home_4_mm_pitch_surface_mount_2_pin_right_angle_sta_2062_2p': 'display_render_sta_2062_2p',
    'electronic_switch_slide_spdt_through_hole_e_switch_eg1218': 'display_render_eg1218',
    'electronic_ferrite_bead_0402_120_ohm_murata_blm15hb121sn1d': 'display_render_blm15hb121sn1d',
    'electronic_connector_dc_power_jack_through_hole_right_angle_same_sky_pj_202a': 'display_render_pj_202a',
    'electronic_fuse_1206_resettable_0_5_amp_13_2_volt_bourns_mf_nsmf050_2': 'display_render_bourns_nsmf050',
    'electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_same_sky_sj2_3593d_smt_tr': 'display_render_sj2_3593d',
    'electronic_connector_dc_power_jack_surface_mount_right_angle_adam_tech_adc_028_1_t_r_pa10t': 'display_render_adc_028_1_pa10t',
    'electronic_connector_dc_power_jack_through_hole_right_angle_same_sky_pj_102ah': 'display_render_pj_102ah',
    'electronic_switch_tactile_surface_mount_g_switch_gt_tc054b_h035_l1': 'display_render_gt_tc054b_h035_l1',
    'electronic_switch_tactile_surface_mount_g_switch_gt_tc054a_h035_l1': 'display_render_gt_tc054a_h035_l1',
    'electronic_connector_micro_usb_surface_mount_5_pin_right_angle_morethanall_misb_sw_5b_lf': 'display_render_morethanall_misb_sw_5b_lf',
    'electronic_transistor_sot_416fl_mosfet_n_channel_enhancement_mode_20_volt_200_milliamp_rohm_re1c002untcl': 'display_render_re1c002untcl',
    'electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_16_mhz_15_pf_murata_electronics_cstce16m0v53_r0': 'display_render_cstce16m0v53',
    'electronic_connector_mini_usb_surface_mount_5_pin_right_angle_wurth_elektronik_65100516121': 'display_render_wurth_65100516121',
    'electronic_connector_header_1_27_mm_pitch_surface_mount_dual_row_10_pin_shrouded_with_posts_kls_kls1_202ce_10_t3_b_r': 'display_render_kls1_202ce_10_t3_b_r',
    'electronic_connector_header_1_27_mm_pitch_through_hole_dual_row_10_pin_samtec_ftsh_105_01_l_d': 'display_render_ftsh_105_01_l_d',
    'electronic_led_2121_rgb_common_anode_meihua_mhpa2121urgbdt': 'display_render_mhpa2121urgbdt',
    'electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15': 'display_render_sk6805_ec15',
    'electronic_led_2020_rgb_apa102_led_color_apa102_2020': 'display_render_apa102_2020',
}


def _reviewed_led_bundle(part_id, folder, adapter):
    from kicad_agents.publish_reviewed_display import validate
    queue = adapter + '_queue'
    try:
        validate(part_id, folder, queue)
        return
    except (OSError, ValueError, KeyError, TypeError):
        pass
    folder.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='reviewed-led-', dir=folder.parent) as temporary:
        staging = Path(temporary) / 'output'
        staging.mkdir()
        subprocess.run([os.environ.get('OOMP_DETAILED_RENDER_PYTHON', cad_python()), '-m',
                        'kicad_agents.' + adapter, '--output', str(staging)],
                       cwd=ROOT, check=True, timeout=1800)
        validate(part_id, staging, queue)
        # Keep the prior bundle available for rollback if any replacement fails.
        folder.mkdir(parents=True, exist_ok=True)
        names = ('render.png', 'preview.webp', 'manifest.json')
        backup = Path(temporary) / 'backup'
        backup.mkdir()
        for name in names:
            if (folder / name).exists():
                shutil.copy2(folder / name, backup / name)
        installed = []
        try:
            for name in names:
                os.replace(staging / name, folder / name)
                installed.append(name)
            validate(part_id, folder, queue)
        except Exception:
            for name in reversed(installed):
                if (backup / name).exists():
                    os.replace(backup / name, folder / name)
                else:
                    (folder / name).unlink(missing_ok=True)
            raise


def run(part, report, directory):
    directory=Path(directory).resolve(); data=directory/'data'
    detailed_recipe=ROOT/'source_file/display_render/recipes.json'
    recipes=json.loads(detailed_recipe.read_text(encoding='utf-8')) if detailed_recipe.is_file() else {}
    if directory.name in recipes:
        recipe=recipes[directory.name]
        from kicad_agents.required_render_adapter import required_adapter
        if required_adapter(recipe):
            # Only explicit, hash-pinned adapters may replace the generic view.
            # The dispatcher stages and validates both views before installing.
            from kicad_agents.specialized_render_dispatch import dispatch
            dispatch(directory.name, recipe, data/'display_render',
                     os.environ.get('OOMP_DETAILED_RENDER_PYTHON', cad_python()))
            from working_oomp_populate_display_render import apply_extras
            apply_extras({directory.name: part})
            if not part.get('display_render'):
                raise ValueError('Specialized render did not pass provenance verification')
            return {'status':'detailed','image':'data/display_render/render.png'}
        if directory.name in _REVIEWED_LED_RENDERERS:
            _reviewed_led_bundle(directory.name, data/'display_render', _REVIEWED_LED_RENDERERS[directory.name])
            from working_oomp_populate_display_render import apply_extras
            apply_extras({directory.name: part})
            if not part.get('display_render'):
                raise ValueError('Detailed render did not pass provenance verification')
            return {'status':'detailed','image':'data/display_render/render.png'}
        module='kicad_agents.display_render_radial' if recipe.get('family')=='radial_aluminum_capacitor' else 'kicad_agents.display_render'
        subprocess.run([os.environ.get('OOMP_DETAILED_RENDER_PYTHON',cad_python()),'-m',module,directory.name],cwd=ROOT,check=True,timeout=1800)
        from working_oomp_populate_display_render import apply_extras
        apply_extras({directory.name:part})
        if not part.get('display_render'):
            raise ValueError('Detailed render did not pass provenance verification')
        return {'status':'detailed','image':'data/display_render/render.png'}
    recipe = intake_recipe(part, report, directory, recipes)
    if recipe:
        from kicad_agents.required_render_adapter import required_adapter
        if required_adapter(recipe):
            raise ValueError('This derived recipe requires a package adapter; specialized dispatch is not registered')
        from working_oomp_populate_display_render import apply_extras
        apply_extras({directory.name: part}, recipes_override={directory.name: recipe})
        if part.get('display_render'):
            return {'status':'detailed','image':'data/display_render/render.png'}
        with tempfile.TemporaryDirectory(prefix='oomp-intake-recipe-') as temporary:
            recipe_file = Path(temporary) / 'recipe.json'
            recipe_file.write_text(json.dumps(recipe), encoding='utf-8')
            render_env = os.environ.copy()
            render_env.setdefault('OOMP_RENDER_BACKEND', 'auto')
            render_env['OOMP_KICAD_3DMODEL_DIR'] = str(data / 'kicad_models')
            command = [os.environ.get('OOMP_DETAILED_RENDER_PYTHON', cad_python()), '-m',
                       'kicad_agents.intake_detailed_render', directory.name, str(recipe_file)]
            result = subprocess.run(command, cwd=ROOT, env=render_env, timeout=1800)
            apply_extras({directory.name: part}, recipes_override={directory.name: recipe})
            if (not part.get('display_render') and result.returncode
                    and render_env['OOMP_RENDER_BACKEND'] in ('auto', 'auto_cuda')):
                warnings.warn('Automatic renderer failed to produce a verified final. Retrying with the scalar backend.')
                render_env['OOMP_RENDER_BACKEND'] = 'scalar'
                result = subprocess.run(command, cwd=ROOT, env=render_env, timeout=1800)
                apply_extras({directory.name: part}, recipes_override={directory.name: recipe})
        if not part.get('display_render'):
            result.check_returncode()
            raise ValueError('Detailed intake render did not pass provenance verification')
        if result.returncode:
            warnings.warn(f'Renderer exited with code {result.returncode} after producing verified final assets')
        return {'status':'detailed','image':'data/display_render/render.png'}
    if part.get('model_3d') or part.get('display_render'):
        return {'status':'detailed_existing'}
    available=[m for m in report.get('models',[]) if str(m.get('file','')).lower().endswith(('.step','.stp'))]
    if not available: return {'status':'no_step_model'}
    model=(data/available[0]['file']).resolve()
    if not model.is_relative_to((data/'kicad_models').resolve()) or not model.is_file():
        raise ValueError('Intake model is missing or outside the part model directory')
    folder=data/'intake_render'; folder.mkdir(parents=True,exist_ok=True)
    label=part.get('part_number_manufacturer') or part.get('name_readable_override') or directory.name
    placement=available[0].get('placement',[])
    input_hash=hashlib.sha256(model.read_bytes()+str(label).encode('utf-8')+json.dumps(placement).encode('utf-8')+
        Path(__file__).read_bytes()+
        (AGENTS/'intake_step_mesh.py').read_bytes()+(AGENTS/'intake_blender_scene.py').read_bytes()).hexdigest()
    manifest_path=folder/'manifest.json'
    if manifest_path.is_file():
        try:
            old=json.loads(manifest_path.read_text(encoding='utf-8'))
            files=('render.png','preview.webp','scene.blend')
            if old.get('input_sha256')==input_hash and all((folder/x).is_file() and
                hashlib.sha256((folder/x).read_bytes()).hexdigest()==old.get('artifacts',{}).get(x) for x in files):
                return {'status':'placeholder','image':'data/intake_render/render.png','preview':'data/intake_render/preview.webp',
                        'provenance':'data/intake_render/manifest.json','scene':'data/intake_render/scene.blend'}
        except (OSError,ValueError,TypeError): pass
    with tempfile.TemporaryDirectory(prefix='oomp_intake_render_') as temp:
        mesh=Path(temp)/'mesh.json'
        subprocess.run([cad_python(),str(AGENTS/'intake_step_mesh.py'),str(model),str(mesh)],check=True,timeout=300)
        apply_placement(mesh,placement)
        subprocess.run([blender_path(),'--background','--factory-startup','--python-exit-code','1','--python',str(AGENTS/'intake_blender_scene.py'),'--',str(mesh),str(folder),str(label)],check=True,timeout=900)
    from PIL import Image
    with Image.open(folder/'render.png') as im:
        im.thumbnail((300,300)); im.save(folder/'preview.webp',quality=90)
    manifest={'status':'placeholder','part_id':directory.name,'source_model':available[0]['file'],
              'source_model_sha256':hashlib.sha256(model.read_bytes()).hexdigest(),
              'label':str(label),'label_note':'Scene label, not an assertion of package markings.',
              'placement':placement,'renderer':'Blender Cycles CPU', 'image':'render.png','scene':'scene.blend','input_sha256':input_hash,
              'artifacts':{x:hashlib.sha256((folder/x).read_bytes()).hexdigest() for x in ('render.png','preview.webp','scene.blend')}}
    (folder/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    return {'status':'placeholder','image':'data/intake_render/render.png','preview':'data/intake_render/preview.webp',
            'provenance':'data/intake_render/manifest.json','scene':'data/intake_render/scene.blend'}
