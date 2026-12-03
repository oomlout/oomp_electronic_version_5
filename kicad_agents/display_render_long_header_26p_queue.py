"""Reviewed 26-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch_26_30 import part_id, prepare_for

PART = part_id(26)


def prepare(recipes):
    return prepare_for(26, recipes)
