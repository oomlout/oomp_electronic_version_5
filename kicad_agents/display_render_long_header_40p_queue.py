"""Reviewed 40-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch_36_40 import part_id, prepare_for

PART = part_id(40)


def prepare(recipes):
    return prepare_for(40, recipes)
