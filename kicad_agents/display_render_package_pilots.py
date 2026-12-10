"""Stage a reviewed LED, tactile switch or accelerometer recipe by exact catalogue ID."""
import argparse
import json
import os
from pathlib import Path
import tempfile

import yaml

from kicad_agents.display_render import RECIPES, ROOT, digest, locate_model


LED_MODELS = {
    (3, 'red'): 'e83c2186ad887c36d869f44e28c7b80646ea10cb388697b4380f5a2777268371',
    (3, 'green'): '81224f128049d0bd39e0a62c2b64653cca43e6b04b149b4cf77fdb5679383351',
    (3, 'blue'): '9da06e1cfb8048d8fa924d5b90b3df665a242f6d03b3954061931c21a950e45b',
    (3, 'yellow'): 'e0ac2cea7cee29d3d5cbcc8e76f714bc78db8c7c678ca47f30496d0785aebea1',
    (5, 'red'): '7cc5086e6ee1fb4853d1fb74675a61a436c8811204094823b31f04ce788e5d40',
    (5, 'green'): '9aa25063ca05fb1d3573e1e427769b4f2ef9a5832d4a89322385d5913a37c8bf',
    (5, 'blue'): '5bcd77119f93de4a0025074960f21920e4b0153545fc4d5c1533504c7bdc6a71',
    (5, 'yellow'): '18bd4af52cbd06c12e58c725a95fbad80a3c3067b0c4c6469c588191b0857065',
    **{(10, c): 'a0aacc9e1e22d95cc274881babb523f021670a37714b4b45a4a967f16d61f527'
       for c in ('red', 'green', 'blue', 'yellow')},
}
PILOTS = {
    **{f'electronic_led_{size}_mm_{colour}_tint': (size, colour) for size, colour in LED_MODELS},
    'electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016': 'xunpu',
    'electronic_switch_tactile_surface_mount_omron_b3fs_100xp': 'omron',
    'electronic_sensor_accelerometer_lga_14_analog_devices_adxl343': 'ADXL343',
    'electronic_sensor_accelerometer_lga_14_analog_devices_adxl345': 'ADXL345',
}
SILVER = '0.824,0.820,0.781'
DARK = '0.148,0.145,0.145'


def require(actual, expected, field):
    if actual != expected:
        raise ValueError(f'{field} differs from the reviewed source: {actual!r}')


def model(path, sha, bounds, colours, author):
    return {
        'relative_path': path, 'sha256': sha, 'expected_bounds_mm': bounds,
        'dimension_tolerance_mm': .015, 'role_by_source_colour': colours,
        'required_roles': sorted(set(colours.values())),
        'copyright': author, 'license': 'CC-BY-SA-4.0 with KiCad library exception',
        'license_url': 'https://www.kicad.org/libraries/license/',
        'source_url': 'https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/' + path,
    }


def led(part, selection):
    size, variant = selection
    lens, rgb = {
        'red': ('0.700,0.100,0.050', [.48, .012, .006]),
        'green': ('0.100,0.700,0.050', [.012, .32, .018]),
        'blue': ('0.050,0.100,0.700', [.008, .035, .48]),
        'yellow': ('0.980,0.840,0.064' if size == 3 else '0.980,0.840,0.066', [.72, .44, .012]),
    }[variant]
    bounds, author = {3: ([3.4, 3.8, 10.8], '2017 kicad StepUp'),
                      5: ([5.4, 5.8, 14.1], '2018 kicad StepUp'),
                      10: ([10.5, 11, 18.5], '2017 kicad StepUp')}[size]
    filename = f'LED_D{size}.0mm' + ('' if variant == 'red' or size == 10 else '_' + variant.title())
    if size == 10:
        lens = '0.700,0.100,0.050'
    require(part.get('name_proper'), f'LED {variant.title()} Tint {size}_MM', 'lens')
    require(part['kicad']['machine_solder'], f'LED_THT:LED_D{size}.0mm', 'footprint')
    require(part['dimensions_mm'], dict(length=size, width=size), 'diameter')
    require(part.get('manufacturers'), [], 'generic manufacturer selection')
    return dict(family='led', package=f'radial_{size}mm_tinted',
                represented_manufacturer='Unspecified', represented_mpn=f'generic {size} mm {variant} tinted LED',
                model=model(f'LED_THT.3dshapes/{filename}.step', LED_MODELS[selection], bounds,
                            {lens: 'ceramic', SILVER: 'termination'}, author),
                unlit_lens_linear_rgb=rgb,
                appearance_status=f'Unpowered, {variant}-tinted {size} mm radial LED. The KiCad model includes the flange and two leads. '
                                  'Dye, transmission and lead finish are illustrative. Internal die and bond wire are omitted.' +
                                  (' Leads are clipped to equal 5 mm lengths; the flat identifies polarity.' if size == 10 else ''))


def switch(part, variant, source):
    if variant == 'xunpu':
        require(part.get('part_number_manufacturer'), 'TS-1088-AR02016', 'MPN')
        require(part.get('manufacturer'), 'XUNPU', 'manufacturer')
        require(part['dimensions_mm'], dict(length=3.9, width=3, height=2), 'body dimensions')
        require(part['kicad']['machine_solder'], 'Button_Switch_SMD:SW_SPST_TS-1088-xR020', 'footprint')
        require(digest(source / 'datasheet.pdf'), '368d4cc2c26b08cb63e1b67193f671d0860b6d3fb2e6b9f2696ffade401afc30', 'drawing')
        maker, mpn = 'XUNPU', 'TS-1088-AR02016'
        filename, sha = 'SW_SPST_TS-1088-xR020', 'ebfe1a50181c9a502cd98b44b03a5ce8568ff7c77d4fd5906caaef4b9a290da8'
        bounds, note = [5, 3, 2], 'Two-terminal switch with a 3.9 mm body and a 5 mm terminal span.'
    else:
        require(part['name_proper'], 'Switch Surface Mount Omron B3FS 100XP TACTILE', 'switch family')
        require(part['dimensions_mm'], dict(length=8, width=8), 'catalogue outline')
        maker, mpn = 'Omron', 'B3FS-1000P (representative of B3FS-100xP)'
        filename, sha = 'SW_SPST_Omron_B3FS-100xP', 'b329c059bd0fc4def23f1dbf3a8ab42d79451e42368166bfa454033e4741fdc1'
        bounds = [8, 6.3, 3.1]
        note = 'Black-plunger B3FS-1000P illustrates the B3FS-100xP family. Other force variants use ivory or blue. Nominal body is 6 mm square.'
    return dict(family='switch', package=filename, represented_manufacturer=maker, represented_mpn=mpn,
                model=model(f'Button_Switch_SMD.3dshapes/{filename}.step', sha, bounds,
                            {DARK: 'coating', '0.508,0.508,0.508': 'termination', SILVER: 'termination'}, '2025 KiCad'),
                appearance_status=note + ' The plunger is at rest. Metal finish and housing colour are illustrative.')


def sensor(part, device):
    require(part['name_proper'], f'Sensor Lga 14 Analog Devices {device} ACCELEROMETER', 'device')
    require(part['dimensions_mm'], dict(length=5, width=3), 'package dimensions')
    require(part['dimension_reference']['document'], f'Analog Devices {device} datasheet, CC-14-1', 'case')
    geometry = model('Package_LGA.3dshapes/LGA-14_3x5mm_P0.8mm_LayoutBorder1x6y.step',
                     '5dc3991aa9836ef8c4adbbd416d6b7120b072db0b1c3fb70a61b01c8794d014e', [3, 5, .78],
                     {DARK: 'coating', SILVER: 'termination', '0.691,0.664,0.598': 'pin_indicator'}, '2018 kicad StepUp')
    geometry['display_scale_xyz'] = [1, 1, .95 / .78]
    return dict(family='sensor', package='CC-14-1', represented_manufacturer='Analog Devices',
                represented_mpn=device, model=geometry,
                appearance_status='KiCad 14-pad LGA with a pin-one recess. Its 0.78 mm height is scaled to the nominal 0.95 mm. '
                                  'Pad thickness, recess depth and finishes are approximate.')


def prepare(part_id):
    source = ROOT / 'parts_source' / part_id
    variant = PILOTS[part_id]
    part = yaml.safe_load((source / 'working.yaml').read_text(encoding='utf8'))
    family = part_id.split('_')[1]
    marking = dict(policy='unmarked_illustration', text='', font_file='arialbd.ttf',
                   appearance_status='Shown unmarked. No product inscription is established for this illustration.')
    if family == 'led':
        recipe, evidence = led(part, variant), 'TINTED_RADIAL_LED'
        if variant[0] == 10:
            evidence = '10MM_RADIAL_LED_RESEARCH'
        elif variant not in {(3, 'red'), (5, 'green')}:
            evidence = 'TINTED_RADIAL_LED_EXTENSION'
    elif family == 'switch':
        recipe, evidence = switch(part, variant, source), 'TS1088_B3FS'
    else:
        recipe, evidence = sensor(part, variant), 'ADXL34X_LGA'
        marking.update(policy='illustrative_literal', text=variant, maximum_width_mm=2.95, maximum_height_mm=.56,
                       rotation_degrees=90, appearance_status=f'{variant} is illustrative lettering. Production text, typography and lot code are unverified.')
    path = Path('kicad_agents/component_records') / (f'DISPLAY_RENDER_{evidence}.md' if evidence == '10MM_RADIAL_LED_RESEARCH' else f'DISPLAY_RENDER_{evidence}_PILOT.md')
    marking['evidence'] = dict(file=path.as_posix(), sha256=digest(ROOT / path),
                               document=path.stem, source_record=f'parts_source/{part_id}/working.yaml')
    recipe.update(schema_version=1, marking=marking, disable_bump_for=recipe['model']['required_roles'],
                  output=dict(pixels=1400, samples=256, thumbnail_pixels=480))
    require(digest(locate_model(recipe['model']['relative_path'])), recipe['model']['sha256'], 'STEP SHA-256')
    return recipe


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part_id', choices=PILOTS, nargs='+')
    parser.add_argument('--add', action='store_true')
    args = parser.parse_args()
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    for part_id in args.part_id:
        candidate = prepare(part_id)
        if part_id in recipes:
            require(recipes[part_id], candidate, part_id)
        recipes[part_id] = candidate
        print(part_id, candidate['model']['relative_path'])
    if args.add:
        with tempfile.NamedTemporaryFile(dir=RECIPES.parent, delete=False) as temp:
            temp.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf8'))
        try:
            if RECIPES.read_bytes() != original:
                raise RuntimeError('Recipe inventory changed. Retry with fresh inputs.')
            os.replace(temp.name, RECIPES)
        finally:
            Path(temp.name).unlink(missing_ok=True)


if __name__ == '__main__':
    main()
