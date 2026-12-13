"""Select the exact C5661 IDC box header render candidate."""
from kicad_agents.display_render_idc_box_header_family import part_id, prepare_for


PART = part_id('C5661')


def prepare(recipes):
    return prepare_for('C5661')
