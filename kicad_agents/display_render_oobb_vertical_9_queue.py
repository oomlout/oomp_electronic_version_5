"""Reviewed vertical OOBB 9-contact header queue."""
from kicad_agents.display_render_oobb_vertical_7_10_batch import part_id, prepare_for

PART = part_id('9')


def prepare(recipes):
    return prepare_for('9', recipes)
