"""Select the exact JST PH 10-position SMT side-entry render candidate."""
from kicad_agents.display_render_jst_ph_sm4_side_family import part_id, prepare_for


PART = part_id(10)


def prepare(recipes):
    return prepare_for(10, recipes)
