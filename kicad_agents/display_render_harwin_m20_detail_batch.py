"""Stage drawing-reviewed Harwin M20-106 housing detail recipes, 1–5."""
import copy
import json
import os
import tempfile
from importlib import import_module
from pathlib import Path

from kicad_agents.display_render import ROOT, RECIPES, digest

MODEL = 'kicad_agents/display_model_harwin_housing_detail.py'
EVIDENCE = 'kicad_agents/component_records/DISPLAY_RENDER_HARWIN_M20_HOUSING_DETAIL_REVIEW.md'


def original_queue(n):
    if type(n) is not int or n not in range(1, 6):
        raise ValueError('Choose one of the reviewed one- to five-position housings')
    return import_module(f'kicad_agents.display_render_harwin_m20_housing_{n}p_queue')


def prepare_for(n, recipes):
    original = original_queue(n)
    recipe = copy.deepcopy(original.prepare(recipes))
    source_pdf = ROOT / 'parts_source' / original.PART / 'datasheet.pdf'
    if digest(source_pdf) != original.DRAWING_SHA:
        raise ValueError('Restored local source drawing changed')
    recipe['model'].update(relative_path=MODEL, sha256=digest(ROOT / MODEL),
        source_url='https://github.com/oomlout/oomp_electronic_version_5/blob/main/' + MODEL,
        copyright='OOMP drawing-based STEP detail reconstruction',
        license='Project source; display-only geometry')
    recipe['marking']['evidence'].update(file=EVIDENCE, sha256=digest(ROOT / EVIDENCE),
        document='Harwin M20-106 drawing and side-detail reconstruction review')
    recipe['marking']['appearance_status'] = ('Unpainted pin-one triangle represented in the model; '
                                               'other mould marks are not reproduced.')
    recipe['appearance_status'] = (f'Drawing-based Harwin M20-106{n:02d}00 housing with illustrative black PPE+PS. '
        'Side retention features and pin-one triangle are reconstructed; their fine dimensions and cavities are simplified. '
        'Not manufacturer CAD. Display only.')
    return recipe


def stage(n):
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    queue = original_queue(n)
    new = prepare_for(n, recipes)
    current = recipes.get(queue.PART)
    if current not in (None, queue.prepare(recipes), new):
        raise ValueError('Unexpected existing recipe; preserve for review')
    recipes[queue.PART] = new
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


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positions', type=int, choices=range(1, 6))
    parser.add_argument('--add', action='store_true')
    args = parser.parse_args()
    if args.add:
        stage(args.positions)
        print('Staged', original_queue(args.positions).PART)
    else:
        prepare_for(args.positions, json.loads(RECIPES.read_bytes()))
        print('Validated', original_queue(args.positions).PART)
