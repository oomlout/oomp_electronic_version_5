"""Reviewed JST B7B-PH-SM4-TB display recipe."""
from kicad_agents.display_render_jst_ph_sm4_family import part_id, prepare_for


PART = part_id(7)


def prepare(recipes):
    return prepare_for(7, recipes)
