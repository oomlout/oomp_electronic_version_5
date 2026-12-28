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
    'electronic_transistor_sot_416fl_mosfet_n_channel_enhancement_mode_20_volt_200_milliamp_rohm_re1c002untcl': 'display_render_re1c002untcl',
    'electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_16_mhz_15_pf_murata_electronics_cstce16m0v53_r0': 'display_render_cstce16m0v53',
    'electronic_connector_mini_usb_surface_mount_5_pin_right_angle_wurth_elektronik_65100516121': 'display_render_wurth_65100516121',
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
