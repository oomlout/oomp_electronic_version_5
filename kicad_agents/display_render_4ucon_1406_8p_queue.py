"""Select the exact 8-position 4UCON 1406 render candidate."""
from kicad_agents.display_render_4ucon_1406_family import part_id, prepare_for


PART = part_id(8)


def prepare(recipes):
    return prepare_for(8)
