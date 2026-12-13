"""Stage a generic 10 mm clear-lens LED using the reviewed KiCad model."""
import argparse
import json
import os
import tempfile
from pathlib import Path

import yaml
from kicad_agents import display_render as renderer
from kicad_agents.display_render_package_pilots import model, SILVER

PART = 'electronic_led_10_mm_white'
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_GENERIC_10MM_WHITE_UNSPECIFIED.md')
STEP = 'LED_THT.3dshapes/LED_D10.0mm.step'
SHA = 'a0aacc9e1e22d95cc274881babb523f021670a37714b4b45a4a967f16d61f527'


def recipe():
    source = renderer.ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    if (record.get('taxonomy_3') != '10_mm' or record.get('taxonomy_4') != 'white'
            or record.get('taxonomy_5') not in (None, '') or record.get('manufacturer') not in (None, '')
            or record.get('part_number_manufacturer') not in (None, '')
            or record.get('dimensions_mm') != {'length': 10.0, 'width': 10.0}
            or (record.get('kicad') or {}).get('machine_solder') != 'LED_THT:LED_D10.0mm'):
        raise ValueError('Generic 10 mm white unspecified lens source changed')
    if renderer.digest(renderer.locate_model(STEP)) != SHA:
        raise ValueError('KiCad model changed')
    return {
        'schema_version': 1, 'family': 'led', 'package': 'radial_10mm_clear',
        'represented_manufacturer': 'Unspecified', 'represented_mpn': 'generic 10 mm white LED',
        'model': model(STEP, SHA, [10.5, 11, 18.5],
                       {'0.700,0.100,0.050': 'ceramic', SILVER: 'termination'}, '2017 kicad StepUp'),
        'unlit_lens_linear_rgb': [.78, .78, .76],
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'appearance_status': 'The flange flat identifies the cathode.',
                    'evidence': {'file': EVIDENCE.as_posix(), 'sha256': renderer.digest(renderer.ROOT / EVIDENCE),
                                 'document': 'Generic 10 mm white unspecified lens LED',
                                 'source_record': f'parts_source/{PART}/working.yaml'}},
        'appearance_status': ('Unpowered generic white-emitting 10 mm LED; lens treatment is unspecified and the clear lens is illustrative. '
                              'The material is illustrative; internal die and bond wire are omitted. '
                              'Both leads are clipped to equal lengths; the flange flat indicates the cathode.'),
        'disable_bump_for': ['ceramic', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', action='store_true')
    args = parser.parse_args()
    candidate = recipe()
    path = renderer.RECIPES
    original = path.read_bytes()
    recipes = json.loads(original)
    if PART in recipes and recipes[PART] != candidate:
        raise ValueError('Existing recipe differs; preserve it')
    if (renderer.ROOT / 'parts' / PART / 'data/display_render/render.png').exists():
        raise ValueError('Existing render must be preserved')
    if args.stage:
        recipes[PART] = candidate
        tmp = None
        try:
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
                tmp = Path(f.name)
                f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf8'))
                f.flush()
                os.fsync(f.fileno())
            if path.read_bytes() != original:
                raise RuntimeError('Recipes changed during preparation')
            os.replace(tmp, path)
        finally:
            if tmp is not None and tmp.exists():
                tmp.unlink()
    print(f'{PART}: source and model checks passed' + ('; staged' if args.stage else ''))


if __name__ == '__main__':
    main()
