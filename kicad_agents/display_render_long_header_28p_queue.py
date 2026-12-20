"""Reviewed 28-position equal-pin header queue."""
from kicad_agents.display_render_long_header_batch_26_30 import part_id, prepare_for

PART = part_id(28)


def prepare(recipes):
    return prepare_for(28, recipes)
