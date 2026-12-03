"""Reviewed vertical OOBB 7-contact header queue."""
from kicad_agents.display_render_oobb_vertical_7_10_batch import part_id, prepare_for

PART = part_id('7')


def prepare(recipes):
    return prepare_for('7', recipes)
