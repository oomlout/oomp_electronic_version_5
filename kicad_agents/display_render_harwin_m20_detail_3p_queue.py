"""Reviewed 3-position Harwin housing detail queue."""
from kicad_agents.display_render_harwin_m20_detail_batch import original_queue, prepare_for

PART = original_queue(3).PART


def prepare(recipes):
    return prepare_for(3, recipes)
