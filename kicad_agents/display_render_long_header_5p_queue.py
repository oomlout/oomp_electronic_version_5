"""Reviewed 5-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch import part_id, prepare_for

PART = part_id(5)

def prepare(recipes):
    return prepare_for(5, recipes)
