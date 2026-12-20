"""Inspect the reviewed geometry for this model family."""

from helper.three_d.common import inspect
from helper.three_d.reviewed import checked_model


def action(part_id):
    return inspect("three_d/jst_xhp1", part_id)


def geometry(part_id):
    checked_model(__file__, part_id, "kicad_agents/display_model_jst_xhp1.py")
    from .geometry import build

    return build()
