"""Reviewed 33-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch_31_35 import part_id, prepare_for

PART = part_id(33)


def prepare(recipes):
    return prepare_for(33, recipes)
