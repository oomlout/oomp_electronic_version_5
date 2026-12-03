"""Reviewed OOBB i2c header queue."""
from kicad_agents.display_render_oobb_basic_batch import part_id, prepare_for

PART = part_id('i2c')


def prepare(recipes):
    return prepare_for('i2c', recipes)
