"""Staging and validation helpers for hash-pinned specialist renderers.

Renderers must be reviewed and explicitly registered before any recipe can
use this path. Individual registered adapters may restrict eligible parts.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from kicad_agents import pinout_render_action as pinout
from kicad_agents.required_render_adapter import adapter_provenance_valid, required_adapter

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ('manifest.json', 'render.png', 'preview.webp', 'mat_manifest.json', 'mat.png', 'mat_preview.webp')

# Explicit names and calling conventions only; never execute an arbitrary
# module named in a recipe. Register only visually reviewed parts.
def _dark_index_args(part_id, staging):
    # Registration is intentionally limited to individually reviewed parts.
    if part_id not in {
        'electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118',
        'electronic_ic_logic_hex_buffer_level_shifter_tssop_16_nexperia_74hc4050pw_118',
    }:
        raise ValueError('Dark-index adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _mmun2133_args(part_id, staging):
    if part_id != 'electronic_transistor_sot_23_bipolar_pnp_bias_resistor_50_volt_100_milliamp_onsemi_mmun2133lt1g':
        raise ValueError('MMUN2133 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _24lc02_args(part_id, staging):
    if part_id != 'electronic_ic_memory_serial_eeprom_2_kilobit_sot_23_5_microchip_24lc02bt_i_ot':
        raise ValueError('24LC02 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _mbr0520_args(part_id, staging):
    if part_id != 'electronic_diode_schottky_sod_123_onsemi_mbr0520lt1g':
        raise ValueError('MBR0520 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _bat54_args(part_id, staging):
    if part_id != 'electronic_diode_schottky_sod_123_onsemi_bat54t1g':
        raise ValueError('BAT54 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _mbr0530_args(part_id, staging):
    if part_id != 'electronic_diode_schottky_sod_123_onsemi_mbr0530t1g':
        raise ValueError('MBR0530 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _smf05_args(part_id, staging):
    if part_id != 'electronic_diode_tvs_array_sot_363_onsemi_smf05ct1g':
        raise ValueError('SMF05 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _tmp102_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_temperature_sot_563_texas_instruments_tmp102aidrlr':
        raise ValueError('TMP102 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _pmeg4005_args(part_id, staging):
    if part_id != 'electronic_diode_schottky_sod_323f_nexperia_pmeg4005ej_115':
        raise ValueError('PMEG4005 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _microchip_23k_symbols_args(part_id, staging):
    if part_id not in {
        'electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn',
        'electronic_ic_memory_serial_sram_64_kilobit_soic_8_microchip_23k640_i_sn',
    }:
        raise ValueError('Microchip SRAM adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _yageo_pe_bar_args(part_id, staging):
    if part_id not in {'electronic_resistor_0603_0_05_ohm',
                       'electronic_resistor_2512_0_05_ohm'}:
        raise ValueError('Yageo PE bar adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _ads1015_logo_args(part_id, staging):
    if part_id != 'electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr':
        raise ValueError('ADS1015 logo adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _aw9523_logo_args(part_id, staging):
    if part_id != 'electronic_ic_interface_gpio_expander_led_driver_tqfn_24_awinic_aw9523btqr':
        raise ValueError('AW9523 logo adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _ft232rl_logo_args(part_id, staging):
    if part_id != 'electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel':
        raise ValueError('FT232RL logo adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _ft231xs_logo_args(part_id, staging):
    if part_id != 'electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r':
        raise ValueError('FT231XS logo adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _avx_taj_logo_args(part_id, staging):
    if part_id != 'electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj':
        raise ValueError('AVX TAJ logo adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _b340a_logo_args(part_id, staging):
    if part_id != 'electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f':
        raise ValueError('B340A logo adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _bme280_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280':
        raise ValueError('BME280 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _bme680_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme680':
        raise ValueError('BME680 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _lc709203_args(part_id, staging):
    if part_id != 'electronic_ic_power_management_battery_fuel_gauge_wlcsp_9_onsemi_lc709203fxe_01mh':
        raise ValueError('LC709203 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _mmc5983_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_three_axis_magnetometer_lga_16_memsic_mmc5983ma':
        raise ValueError('MMC5983 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _ens160_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_air_quality_lga_9_sciosense_ens160_bglm':
        raise ValueError('ENS160 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _amg8833_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_infrared_thermal_array_smd_14_panasonic_amg8833':
        raise ValueError('AMG8833 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _tb6612_args(part_id, staging):
    if part_id != 'electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el':
        raise ValueError('TB6612 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _als_pt19_args(part_id, staging):
    if part_id != 'electronic_sensor_ambient_light_phototransistor_0603_everlight_als_pt19_315c_l177_tr8':
        raise ValueError('ALS-PT19 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _ap63357_args(part_id, staging):
    if part_id != 'electronic_ic_power_management_buck_converter_adjustable_v_dfn3020_13_diodes_incorporated_ap63357dv_7':
        raise ValueError('AP63357 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _bmp085_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_barometric_pressure_lcc_8_bosch_sensortec_bmp085':
        raise ValueError('BMP085 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _bmp280_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_barometric_pressure_lga_8_bosch_sensortec_bmp280':
        raise ValueError('BMP280 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _bmp581_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_barometric_pressure_lga_10_bosch_sensortec_bmp581':
        raise ValueError('BMP581 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _bmi270_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi270':
        raise ValueError('BMI270 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _bno055_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_absolute_orientation_lga_28_bosch_sensortec_bno055':
        raise ValueError('BNO055 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _bno080_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno080':
        raise ValueError('BNO080 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _pca9685_logo_args(part_id, staging):
    if part_id != 'electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118':
        raise ValueError('PCA9685 logo adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _dmg3415_args(part_id, staging):
    if part_id != 'electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7':
        raise ValueError('DMG3415 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _ics43434_args(part_id, staging):
    if part_id != 'electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_invensense_ics_43434':
        raise ValueError('ICS-43434 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _sph0641_args(part_id, staging):
    if part_id != 'electronic_sensor_microphone_digital_pdm_bottom_port_lga_5_knowles_sph0641lm4h_1':
        raise ValueError('SPH0641 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _bmp384_args(part_id, staging):
    if part_id != 'electronic_ic_sensor_barometric_pressure_lga_10_bosch_sensortec_bmp384':
        raise ValueError('BMP384 adapter has not been approved for this part')
    return ['--output', str(staging)]


def _74hc4050d_sample_args(part_id, staging):
    if part_id != 'electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653':
        raise ValueError('74HC4050D sample adapter has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _murata_lqg18hn_args(part_id, staging):
    if part_id != 'electronic_inductor_0603_39_nano_henry':
        raise ValueError('Murata LQG18HN adapter has not been approved for this part')
    return ['--part', part_id, '--recipes', str(ROOT / 'source_file/display_render/recipes.json'), '--output', str(staging)]


def _tdk_mlg1005s_args(part_id, staging):
    if part_id not in {
        'electronic_inductor_0402_3_9_nano_henry',
        'electronic_inductor_0402_68_nano_henry',
        'electronic_inductor_0402_2_2_nano_henry',
    }:
        raise ValueError('TDK MLG1005S adapter has not been approved for this part')
    return ['--part', part_id, '--output', str(staging)]


def _sunlord_6n8_args(part_id, staging):
    if part_id != 'electronic_inductor_0402_6_8_nano_henry':
        raise ValueError('Sunlord 6.8 nH adapter has not been approved for this part')
    return ['--part', part_id, '--output', str(staging)]


def _sunlord_4n7_args(part_id, staging):
    if part_id != 'electronic_inductor_0402_4_7_nano_henry':
        raise ValueError('Sunlord 4.7 nH adapter has not been approved for this part')
    return ['--part', part_id, '--output', str(staging)]


def _sunlord_3n3_args(part_id, staging):
    if part_id != 'electronic_inductor_0402_3_3_nano_henry':
        raise ValueError('Sunlord 3.3 nH adapter has not been approved for this part')
    return ['--part', part_id, '--output', str(staging)]


def _sunlord_2n7_args(part_id, staging):
    if part_id != 'electronic_inductor_0402_2_7_nano_henry':
        raise ValueError('Sunlord 2.7 nH adapter has not been approved for this part')
    return ['--part', part_id, '--output', str(staging)]


def _sunlord_8n2_args(part_id, staging):
    if part_id != 'electronic_inductor_0402_8_2_nano_henry':
        raise ValueError('Sunlord 8.2 nH adapter has not been approved for this part')
    return ['--part', part_id, '--output', str(staging)]


def _led_10mm_args(part_id, staging):
    if part_id not in {'electronic_led_10_mm' + suffix for suffix in (
            '', '_blue_tint', '_clear', '_green', '_green_clear', '_green_tint',
            '_red', '_red_clear', '_red_tint', '_tint', '_white', '_white_clear',
            '_white_tint', '_yellow_tint')}:
        raise ValueError('10 mm LED camera has not been approved for this part')
    return [part_id, '--output', str(staging)]


def _kento_3528r_args(part_id, staging):
    if part_id != 'electronic_led_3528_red_clear_hubei_kento_elec_3528_r':
        raise ValueError('Kento 3528R adapter has not been approved for this part')
    return ['--output', str(staging)]


REGISTRY = {
    'display_render_led_10mm': _led_10mm_args,
    'display_render_kento_3528r': _kento_3528r_args,
    'display_render_knowles_sph0641': _sph0641_args,
    'display_render_invensense_ics43434': _ics43434_args,
    'display_render_pca9685_nxp_logo': _pca9685_logo_args,
    'display_render_diodes_x2_dfn2015_3': _dmg3415_args,
    'display_render_74hc4050d_sample_symbol': _74hc4050d_sample_args,
    'display_render_murata_lqg18hn': _murata_lqg18hn_args,
    'display_render_ft232rl_logo': _ft232rl_logo_args,
    'display_render_ft231xs_logo': _ft231xs_logo_args,
    'display_render_avx_taj_logo': _avx_taj_logo_args,
    'display_render_diodes_b340a_logo': _b340a_logo_args,
    'display_render_bosch_bme680': _bme680_args,
    'display_render_bosch_bmp085': _bmp085_args,
    'display_render_onsemi_lc709203': _lc709203_args,
    'display_render_memsic_mmc5983': _mmc5983_args,
    'display_render_sciosense_ens160': _ens160_args,
    'display_render_panasonic_amg8833': _amg8833_args,
    'display_render_toshiba_tb6612': _tb6612_args,
    'display_render_everlight_als_pt19': _als_pt19_args,
    'display_render_diodes_ap63357': _ap63357_args,
    'display_render_bosch_bno055_marking': _bno055_args,
    'display_render_ceva_bno080_marking': _bno080_args,
    'display_render_dark_index': _dark_index_args,
    'display_render_mmun2133_microdot': _mmun2133_args,
    'display_render_24lc02_plain_index': _24lc02_args,
    'display_render_mbr0520_microdot': _mbr0520_args,
    'display_render_bat54_microdot': _bat54_args,
    'display_render_mbr0530_microdot': _mbr0530_args,
    'display_render_smf05_microdot': _smf05_args,
    'display_render_tmp102_stripe': _tmp102_args,
    'display_render_pmeg4005_stripes': _pmeg4005_args,
    'display_render_microchip_23k_symbols': _microchip_23k_symbols_args,
    'display_render_yageo_pe_bar': _yageo_pe_bar_args,
    'display_render_ads1015_ti_logo': _ads1015_logo_args,
    'display_render_aw9523_logo': _aw9523_logo_args,
    'display_render_bosch_bme280': _bme280_args,
    'display_render_bosch_bmp280': _bmp280_args,
    'display_render_bosch_bmp384': _bmp384_args,
    'display_render_bosch_bmp581': _bmp581_args,
    'display_render_bosch_bmi270_marking': _bmi270_args,
    'display_render_tdk_mlg1005s': _tdk_mlg1005s_args,
    'display_render_sunlord_sdcl1005_8n2': _sunlord_8n2_args,
    'display_render_sunlord_sdcl1005_2n7': _sunlord_2n7_args,
    'display_render_sunlord_sdcl1005_3n3': _sunlord_3n3_args,
    'display_render_sunlord_sdcl1005_6n8': _sunlord_6n8_args,
    'display_render_sunlord_sdcl1005_4n7': _sunlord_4n7_args,
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def validate_bundle(part_id, recipe, folder):
    """Validate a specialist bundle, including its required adapter."""
    _validate_bundle(part_id, recipe, folder, specialist=True)


def validate_standard_bundle(part_id, recipe, folder):
    """Validate an independently rendered standard bundle without an adapter."""
    _validate_bundle(part_id, recipe, folder, specialist=False)


def _validate_bundle(part_id, recipe, folder, *, specialist):
    """Check recipe, evidence, source, geometry, available views and hashes."""
    from kicad_agents.display_render import locate_model
    from kicad_agents.display_render_studio import studio_for_recipe
    from kicad_agents.mat_render_action import current
    from kicad_agents.publish_reviewed_display import validate_images
    from kicad_agents.package_markings import marking_text
    from working_oomp_populate_display_render import (renderer_source_available,
                                                       renderer_supports_marking,
                                                       source_available)
    folder = Path(folder)
    manifest = json.loads((folder / 'manifest.json').read_bytes())
    requirement = required_adapter(recipe)
    if specialist:
        if requirement is None or not adapter_provenance_valid(recipe, manifest, source_available):
            raise ValueError('Specialist adapter source or manifest does not match recipe')
    elif requirement is not None or manifest.get('model', {}).get('adapter_sha256'):
        raise ValueError('Standard bundle cannot have a specialist adapter')
    if manifest.get('part_id') != part_id or manifest.get('purpose') != 'display_only':
        raise ValueError('Wrong part or render purpose')
    recipe_hash = hashlib.sha256(json.dumps(recipe, sort_keys=True).encode()).hexdigest()
    if manifest.get('recipe') != recipe or manifest.get('recipe_sha256') != recipe_hash:
        raise ValueError('Studio render does not match the current recipe')
    studio = json.loads((ROOT / 'source_file/display_render/studio.json').read_bytes())
    expected_studio = studio_for_recipe(studio, recipe)
    if expected_studio is None or manifest.get('studio') != expected_studio:
        raise ValueError('Unknown studio setup')
    renderer_hash = manifest.get('renderer_source_sha256')
    if not renderer_source_available(renderer_hash) or not renderer_supports_marking(renderer_hash, recipe['marking']):
        raise ValueError('Renderer source is unavailable or does not support this marking')
    model = recipe['model']
    relative = model['relative_path']
    model_path = ROOT / relative if relative.startswith('kicad_agents/') else locate_model(relative)
    geometry = manifest['model']
    if digest(model_path) != model['sha256'] or geometry.get('sha256') != model['sha256'] or geometry.get('relative_path') != relative:
        raise ValueError('Package model differs from the recipe')
    expected = [a * b for a, b in zip(model['expected_bounds_mm'], model.get('display_scale_xyz', [1, 1, 1]), strict=True)]
    actual = geometry['actual_bounds_mm']
    if len(actual) != 3 or any(not math.isclose(a, b, abs_tol=model['dimension_tolerance_mm']) for a, b in zip(actual, expected, strict=True)):
        raise ValueError('Package envelope differs from the recipe')
    evidence = recipe['marking']['evidence']
    evidence_path = (ROOT / evidence['file']).resolve()
    if (not evidence_path.is_relative_to(ROOT.resolve()) or not evidence_path.is_file()
            or digest(evidence_path) != evidence['sha256']
            or manifest['marking'].get('evidence_sha256') != evidence['sha256']
            or manifest['marking'].get('text') != marking_text(recipe['marking'])):
        raise ValueError('Marking or evidence differs from the recipe')
    photo_file, photo_hash = evidence.get('sample_photo_file'), evidence.get('sample_photo_sha256')
    if photo_file is not None or photo_hash is not None:
        if not isinstance(photo_file, str) or not isinstance(photo_hash, str):
            raise ValueError('Sample photo provenance is incomplete')
        photo = (ROOT / photo_file).resolve()
        if not photo.is_relative_to(ROOT.resolve()) or not photo.is_file() or digest(photo) != photo_hash:
            raise ValueError('Sample photo evidence differs from the recipe')
    if manifest.get('reused_image') or manifest.get('composite'):
        raise ValueError('This dispatch requires independently rendered studio views')
    validate_images(folder, manifest, recipe)
    if not pinout.complete(folder, recipe):
        raise ValueError('Pinout view is absent or stale')
    if not current(folder):
        raise ValueError('Measuring-mat view is absent or stale')
    from PIL import Image
    for name, size in (('mat.png', recipe['output']['pixels']),
                       ('mat_preview.webp', min(recipe['output']['pixels'], recipe['output']['thumbnail_pixels']))):
        with Image.open(folder / name) as image:
            if image.size != (size, size):
                raise ValueError('Measuring-mat image dimensions differ from recipe')
            image.verify()
    return manifest


def install_bundle(staged, destination, validate):
    """Replace just the generated artifacts; roll back on any failure."""
    staged, destination = Path(staged), Path(destination)
    validate(staged)
    files = ARTIFACTS + (pinout.ARTIFACTS if (staged / pinout.MANIFEST).is_file() else ())
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.specialist-backup-', dir=destination.parent) as tmp:
        backup = Path(tmp)
        for name in files:
            if (destination / name).exists():
                shutil.copy2(destination / name, backup / name)
        installed = []
        try:
            for name in files:
                # Copy to the destination volume first so replacement is atomic.
                intermediate = backup / ('new-' + name)
                shutil.copy2(staged / name, intermediate)
                os.replace(intermediate, destination / name)
                installed.append(name)
            validate(destination)
        except Exception:
            for name in reversed(installed):
                if (backup / name).exists():
                    os.replace(backup / name, destination / name)
                else:
                    (destination / name).unlink(missing_ok=True)
            raise


def dispatch(part_id, recipe, destination, python):
    """Render an allowlisted, live hash-pinned adapter to scratch and install."""
    requirement = required_adapter(recipe)
    if requirement is None:
        raise ValueError('A specialist adapter pin is required')
    module, expected_hash = requirement
    argument_builder = REGISTRY.get(module)
    if argument_builder is None:
        raise ValueError('Specialist adapter has not been registered')
    source = ROOT / 'kicad_agents' / (module + '.py')
    if not source.is_file() or digest(source) != expected_hash:
        raise ValueError('Registered specialist adapter source has changed')
    destination = Path(destination)
    validate = lambda folder: validate_bundle(part_id, recipe, folder)
    try:
        validate(destination)
        return
    except (OSError, ValueError, KeyError, TypeError):
        pass
    temporary_root = ROOT / 'tmp/candidates'
    temporary_root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='specialist-', dir=temporary_root) as tmp:
        part_dir = Path(tmp) / part_id
        staging = part_dir / 'data/display_render'
        staging.mkdir(parents=True)
        command = [str(python), '-m', 'kicad_agents.' + module, *argument_builder(part_id, staging)]
        subprocess.run(command, cwd=ROOT, check=True, timeout=1800)
        if digest(source) != expected_hash:
            raise ValueError('Specialist adapter changed while rendering')
        subprocess.run([str(python), '-c', 'from kicad_agents.mat_render_action import build; import sys; build(sys.argv[1])', str(part_dir)], cwd=ROOT, check=True, timeout=1800)
        pinout.build(part_dir)
        install_bundle(staging, destination, validate)
