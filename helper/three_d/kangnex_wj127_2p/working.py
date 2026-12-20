"""Inspect the reviewed geometry for this model family."""

from helper.three_d.common import inspect
from helper.three_d.reviewed import checked_model


def action(part_id):
    return inspect("three_d/kangnex_wj127_2p", part_id)


def geometry(part_id):
    checked_model(__file__, part_id, "kicad_agents/display_model_kangnex_wj127_2p.py")
    from .geometry import build

    return build()
