"""Reviewed OOBB power header queue."""
from kicad_agents.display_render_oobb_basic_batch import part_id, prepare_for

PART = part_id('power')


def prepare(recipes):
    return prepare_for('power', recipes)
