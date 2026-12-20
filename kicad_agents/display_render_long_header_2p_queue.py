"""Reviewed 2-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch import part_id, prepare_for

PART = part_id(2)

def prepare(recipes):
    return prepare_for(2, recipes)
