"""Reviewed 20-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch_16_20 import part_id, prepare_for

PART = part_id(20)


def prepare(recipes):
    return prepare_for(20, recipes)
