"""Reviewed candidate for the generic eight-position long-tail header."""
import json
import os
from pathlib import Path
import tempfile
from kicad_agents.display_render import RECIPES
from kicad_agents.display_render_right_angle_long_family import part_id, prepare_for

PART = part_id(8)

def prepare(recipes):
    return prepare_for(8, recipes)

def stage():
    original = RECIPES.read_bytes()
    recipes = json.loads(original)
    candidate = prepare(recipes)
    if PART in recipes and recipes[PART] != candidate:
        raise ValueError('Existing different recipe preserved')
    recipes[PART] = candidate
    with tempfile.NamedTemporaryFile(dir=RECIPES.parent, delete=False) as f:
        path = Path(f.name)
        f.write((json.dumps(recipes, ensure_ascii=False, indent=2) + '\n').encode())
        f.flush()
        os.fsync(f.fileno())
    try:
        if RECIPES.read_bytes() != original:
            raise ValueError('Recipes changed during staging')
        os.replace(path, RECIPES)
    finally:
        if path.exists():
            path.unlink()

if __name__ == '__main__':
    stage()
