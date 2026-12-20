"""Inspect the reviewed geometry for this model family."""

from helper.three_d.common import inspect
from helper.three_d.reviewed import checked_model, parameters


def action(part_id):
    return inspect("three_d/jst_ph_sm4_side", part_id)


def geometry(part_id):
    checked_model(__file__, part_id, "kicad_agents/display_model_jst_ph_sm4_side.py")
    values = parameters(__file__, part_id)
    from .geometry import build

    return build(values["positions"])
