"""Reviewed 10-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch_06_10 import part_id, prepare_for

PART = part_id(10)

def prepare(recipes):
    return prepare_for(10, recipes)
