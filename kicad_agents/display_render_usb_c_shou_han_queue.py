"""Prepare a drawing-based SHOU HAN TYPE-C 16PIN 2MD(073) display-only render."""
import json
import os
import tempfile
from pathlib import Path

import yaml
from kicad_agents.display_render import ROOT, RECIPES, digest

PART = 'electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073'
MODEL = 'kicad_agents/display_model_usb_c_shou_han.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_USB_C_SHOU_HAN_REVIEW.md'
DRAWING_SHA = 'd7402f97ab4b2e810374dce52f701fe336d5cdb34d390339ce33046613ad941c'


def prepare(recipes):
    source = ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    dimensions = record.get('connector_dimensions_mm', {})
    if (record.get('part_number_manufacturer') != 'TYPE-C 16PIN 2MD(073)'
            or record.get('dimensions_mm') != {'length': 8.94, 'width': 7.35, 'height': 3.16}
            or any(dimensions.get(k) != v for k, v in {
                'contact_count': 16, 'shell_mount_count': 4, 'shell_width': 8.94,
                'body_depth': 7.35, 'overall_height': 3.16, 'pcb_pad_count': 12}.items())
            or digest(source / 'datasheet.pdf') != DRAWING_SHA
            or digest(ROOT / 'parts' / PART / 'data/datasheet.pdf') != DRAWING_SHA):
        raise ValueError('USB-C identity, drawing or source dimensions changed')
    return {
        'schema_version': 1, 'family': 'connector', 'package': 'usb_c_shou_han_2md_073',
        'represented_manufacturer': 'SHOU HAN', 'represented_mpn': 'TYPE-C 16PIN 2MD(073)',
        'camera_direction': [1.0, -3.0, 1.3],
        'model': {'relative_path': MODEL, 'sha256': digest(ROOT / MODEL),
                  'source_url': 'https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
                  'copyright': 'OOMP drawing-based procedural reconstruction',
                  'license': 'Project source; display-only geometry',
                  'expected_bounds_mm': [8.94, 7.695, 3.16], 'dimension_tolerance_mm': .03,
                  'required_roles': ['coating', 'ceramic', 'termination']},
        'marking': {'policy': 'unmarked_illustration', 'text': '', 'font_file': 'arialbd.ttf',
                    'evidence': {'file': EVIDENCE, 'sha256': digest(ROOT / EVIDENCE),
                                 'document': 'SHOU HAN TYPE-C 16PIN 2MD(073) drawing and model review',
                                 'source_record': f'parts_source/{PART}/working.yaml'},
                    'appearance_status': 'Unmarked illustration; small shell marks are not reproduced.'},
        'disable_bump_for': ['coating', 'ceramic', 'termination'],
        'output': {'pixels': 1400, 'samples': 256, 'thumbnail_pixels': 480},
        'appearance_status': ('Drawing-based SHOU HAN USB-C receptacle with illustrative dark tongue and gold contact appearance. '
                              'Shell apertures, stakes and internal details are simplified; not manufacturer CAD. Display only.')}


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--add', action='store_true')
    args = parser.parse_args()
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    recipe = prepare(recipes)
    if PART in recipes and recipes[PART] != recipe:
        raise ValueError('Existing recipe differs; preserve for review')
    if args.add:
        recipes[PART] = recipe
        temp = None
        try:
            with tempfile.NamedTemporaryFile(dir=RECIPES.parent, delete=False) as f:
                temp = Path(f.name)
                f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode('utf8'))
                f.flush()
                os.fsync(f.fileno())
            if RECIPES.read_bytes() != original:
                raise RuntimeError('Recipes changed while staging')
            os.replace(temp, RECIPES)
        finally:
            if temp is not None and temp.exists():
                temp.unlink()
    print('SHOU HAN candidate staged' if args.add else 'SHOU HAN candidate validated')


if __name__ == '__main__':
    main()
