"""Reviewed 23-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch_21_25 import part_id, prepare_for

PART = part_id(23)


def prepare(recipes):
    return prepare_for(23, recipes)
