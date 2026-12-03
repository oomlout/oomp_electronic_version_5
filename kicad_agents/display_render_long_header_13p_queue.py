"""Reviewed 13-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch_11_15 import part_id, prepare_for

PART = part_id(13)


def prepare(recipes):
    return prepare_for(13, recipes)
