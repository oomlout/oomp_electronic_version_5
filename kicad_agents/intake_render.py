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
