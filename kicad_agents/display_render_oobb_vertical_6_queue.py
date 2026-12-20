"""Reviewed vertical OOBB 6-contact header queue."""
from kicad_agents.display_render_oobb_vertical_2_6_batch import part_id, prepare_for

PART = part_id('6')


def prepare(recipes):
    return prepare_for('6', recipes)
