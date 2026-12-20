"""Reviewed OOBB stepper header queue."""
from kicad_agents.display_render_oobb_basic_batch import part_id, prepare_for

PART = part_id('stepper')


def prepare(recipes):
    return prepare_for('stepper', recipes)
