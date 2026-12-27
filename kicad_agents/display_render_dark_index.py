"""Prototype a dark moulded pin-one index for evidence-reviewed packages.

Not registered with intake. Colour is illustrative of a recessed dark index;
the flat KiCad marker is not a model of the recess. Both views and provenance
must be reviewed before use in the catalogue.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from kicad_agents import display_render as renderer

PARTS = {
    'electronic_ic_logic_octal_bus_transceiver_tri_state_ssop_20_texas_instruments_sn74ahct245dbr',
    'electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653',
    'electronic_ic_logic_hex_buffer_level_shifter_tssop_16_nexperia_74hc4050pw_118',
    'electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss',
    'electronic_ic_microcontroller_enhanced_8051_sop_16_wch_ch552g',
    'electronic_ic_microcontroller_arm_cortex_m0_plus_tqfp_48_microchip_atsamd21g18a_au',
    'electronic_ic_memory_serial_nor_flash_16_megabit_soic_8_150_mil_gigadevice_gd25q16ctig',
    'electronic_ic_memory_serial_nor_flash_16_megabit_soic_8_208_mil_gigadevice_gd25q16csigr',
    'electronic_ic_memory_serial_nor_flash_64_megabit_soic_8_208_mil_gigadevice_gd25q64csigr',
    'electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118',
}
DARK_INDEX = {'type': 'roughplastic', 'diffuse_reflectance': {'type': 'rgb',
              'value': [.006, .007, .008]}, 'alpha': .4, 'int_ior': 1.48}


def darken_scene(scene):
    """Return a separate scene with only the pin indicator material changed."""
    # Mitsuba transform values elsewhere in a scene are not pickleable, so
    # copy only the dictionaries that this adapter changes.
    result = scene.copy()
    shape = result.get('pin_indicator')
    if not isinstance(shape, dict) or shape.get('type') != 'obj':
        raise ValueError('Expected the reviewed pin-indicator mesh')
    shape = shape.copy()
    result['pin_indicator'] = shape
    bsdf = shape.get('bsdf')
    if not isinstance(bsdf, dict):
        raise ValueError('Pin indicator material is missing')
    bsdf = bsdf.copy()
    shape['bsdf'] = bsdf
    if bsdf.get('type') == 'bumpmap':
        bsdf['material'] = copy.deepcopy(DARK_INDEX)
    else:
        shape['bsdf'] = copy.deepcopy(DARK_INDEX)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=sorted(PARTS))
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    import mitsuba as mi

    adapter_hash = renderer.digest(__file__)
    original_scene = renderer.render_scene
    original_load = mi.load_dict

    def render_scene(*pos, **kw):
        def load_scene(scene, *more, **extra):
            return original_load(darken_scene(scene), *more, **extra)
        with patch.object(mi, 'load_dict', load_scene):
            image, details = original_scene(*pos, **kw)
        details['materials']['pin_indicator'] = copy.deepcopy(DARK_INDEX)
        return image, details

    with patch.object(renderer, 'render_scene', render_scene):
        renderer.generate(args.part, output=args.output, pixels=args.pixels,
                          samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Material adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['material_note'] = 'Dark flat marker illustrates a recessed index; not a model of its geometry.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
