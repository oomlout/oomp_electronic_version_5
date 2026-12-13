"""Stage the individually reviewed Hottech 1N5819WS SOD-323 recipe."""
import copy
import hashlib
import json
import os
from pathlib import Path
import tempfile
import yaml

from kicad_agents.display_render import ROOT, RECIPES, digest

PART = 'electronic_diode_schottky_sod_323_guangdong_hottech_1n5819ws'
PILOT = 'electronic_diode_zener_sod_323_jiangsu_changjing_electronics_technology_co_ltd_mmsz5248bs'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_HOTTECH_1N5819WS_REVIEW.md'
PDF_SHA = '609a5bc2fcd5bbb36f47f802b11102f1e140eae519c74b067cb615b4d52d0a4f'
MODEL_SHA = 'cd8619b2119cd95683a2c5e660ab4f2d4db674f696cd6f9e9756f221171a214d'


def recipe(recipes):
    source = ROOT / 'parts_source' / PART
    record = yaml.safe_load((source / 'working.yaml').read_bytes())
    if (record.get('manufacturer') != 'Guangdong Hottech' or record.get('part_number_manufacturer') != '1N5819WS'
            or record.get('dimensions_mm') != {'length': 10.0, 'width': 5.0}
            or (record.get('kicad') or {}).get('machine_solder') != 'Diode_SMD:D_SOD-323'
            or digest(source / 'datasheet.pdf') != PDF_SHA):
        raise ValueError('1N5819WS identity, dimensions, footprint or datasheet changed')
    result = copy.deepcopy(recipes[PILOT])
    if result['model']['sha256'] != MODEL_SHA:
        raise ValueError('KiCad reference model changed')
    result['represented_manufacturer'] = 'Guangdong Hottech'
    result['represented_mpn'] = '1N5819WS'
    result['model']['display_scale_xyz'] = [1, 1, .9 / 1.11]
    result['marking'].update(policy='unmarked_illustration', text='', evidence={'file': EVIDENCE,
        'sha256': digest(ROOT / EVIDENCE), 'document': 'Hottech 1N5817WS–1N5819WS datasheet, pages 1 and 3',
        'source_record': f'parts_source/{PART}/working.yaml'},
        appearance_status='Cathode stripe follows the drawing; product text is unknown and omitted, not asserted absent.')
    result['appearance_status'] = ('KiCad SOD-323 display scaled to 2.5 x 1.25 x 0.9 mm overall; manufacturer drawing ' 
        'specifies 1.6–1.8 x 1.2–1.4 mm body and 2.25–2.75 mm terminal span. Cathode stripe shown; ' 
        'unknown product text omitted. The catalogue 10 x 5 mm dimensions are placeholders. ' 
        'Terminal proportions, moulding and colour are illustrative; not manufacturing CAD.')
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
    print('1N5819WS recipe staged')


if __name__ == '__main__':
    stage()
