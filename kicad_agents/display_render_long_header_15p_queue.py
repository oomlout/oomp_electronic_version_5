"""Reviewed 15-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch_11_15 import part_id, prepare_for

PART = part_id(15)


def prepare(recipes):
    return prepare_for(15, recipes)
