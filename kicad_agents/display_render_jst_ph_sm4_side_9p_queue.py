"""Select the exact JST PH 9-position SMT side-entry render candidate."""
from kicad_agents.display_render_jst_ph_sm4_side_family import part_id, prepare_for


PART = part_id(9)


def prepare(recipes):
    return prepare_for(9, recipes)
