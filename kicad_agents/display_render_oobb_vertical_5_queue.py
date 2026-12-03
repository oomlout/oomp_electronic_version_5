"""Reviewed vertical OOBB 5-contact header queue."""
from kicad_agents.display_render_oobb_vertical_2_6_batch import part_id, prepare_for

PART = part_id('5')


def prepare(recipes):
    return prepare_for('5', recipes)
