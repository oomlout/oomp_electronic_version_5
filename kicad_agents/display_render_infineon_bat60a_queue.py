"""Stage the individually reviewed Infineon BAT60A SOD-323 recipe."""
import copy
import hashlib
import json
import os
from pathlib import Path
import tempfile
import yaml

from kicad_agents.display_render import ROOT, RECIPES, digest

PART = 'electronic_diode_schottky_sod_323_infineon_bat60a'
PILOT = 'electronic_diode_zener_sod_323_jiangsu_changjing_electronics_technology_co_ltd_mmsz5248bs'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_INFINEON_BAT60A_REVIEW.md'
PDF_SHA = '86aba710f6c93de0927f27879d199188f6227d87f497f179ebf7b9d43be654a0'
MODEL_SHA = 'cd8619b2119cd95683a2c5e660ab4f2d4db674f696cd6f9e9756f221171a214d'


def recipe(recipes):
    source = ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    if (record.get('manufacturer') != 'Infineon' or record.get('part_number_manufacturer') != 'BAT60A'
            or record.get('dimensions_mm') != {'length': 1.7, 'width': 1.25, 'height': .9}
            or (record.get('kicad') or {}).get('machine_solder') != 'Diode_SMD:D_SOD-323'
            or digest(source / 'datasheet.pdf') != PDF_SHA):
        raise ValueError('BAT60A identity, dimensions, footprint or datasheet changed')
    result = copy.deepcopy(recipes[PILOT])
    if result['model']['sha256'] != MODEL_SHA:
        raise ValueError('KiCad reference model changed')
    result['represented_manufacturer'] = 'Infineon'
    result['represented_mpn'] = 'BAT60A'
    result['model']['display_scale_xyz'] = [1, 1, .9 / 1.11]
    result['marking'].update(text='3', evidence={'file': EVIDENCE,
        'sha256': digest(ROOT / EVIDENCE), 'document': 'Infineon BAT60A datasheet, pages 1 and 5',
        'source_record': f'parts_source/{PART}/working.yaml'},
        appearance_status='Infineon specifies white/3 and a cathode stripe; typeface, placement and finish are illustrative.')
    result['appearance_status'] = ('KiCad SOD-323 illustration scaled to nominal 2.5 x 1.25 x 0.9 mm overall, '
        'with cathode stripe and white 3 code. The drawing gives a 1.7 x 1.25 mm nominal body. '
        'Scaled terminal proportions, moulding details, colours and finish are illustrative; not manufacturing CAD.')
    return result


def stage():
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    candidate = recipe(recipes)
    if PART in recipes and recipes[PART] != candidate:
        raise ValueError('Existing recipe differs')
    if (ROOT / 'parts' / PART / 'data/display_render/render.png').exists():
        raise ValueError('Existing render must be preserved')
    recipes[PART] = candidate
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=RECIPES.parent, delete=False) as f:
            temp = Path(f.name)
            f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode())
            f.flush()
            os.fsync(f.fileno())
        if RECIPES.read_bytes() != original:
            raise RuntimeError('Recipes changed during preparation')
        os.replace(temp, RECIPES)
    finally:
        if temp and temp.exists():
            temp.unlink()
    print('BAT60A recipe staged')


if __name__ == '__main__':
    stage()
