"""Select the exact JST PH 12-position SMT side-entry render candidate."""
from kicad_agents.display_render_jst_ph_sm4_side_family import part_id, prepare_for


PART = part_id(12)


def prepare(recipes):
    return prepare_for(12, recipes)
