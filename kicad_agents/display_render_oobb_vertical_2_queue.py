"""Reviewed vertical OOBB 2-contact header queue."""
from kicad_agents.display_render_oobb_vertical_2_6_batch import part_id, prepare_for

PART = part_id('2')


def prepare(recipes):
    return prepare_for('2', recipes)
