"""Reviewed OOBB basic header queue."""
from kicad_agents.display_render_oobb_basic_batch import part_id, prepare_for

PART = part_id('basic')


def prepare(recipes):
    return prepare_for('basic', recipes)
