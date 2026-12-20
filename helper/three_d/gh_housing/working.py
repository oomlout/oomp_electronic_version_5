"""Inspect the reviewed geometry for this model family."""

from helper.three_d.common import inspect
from helper.three_d.reviewed import checked_model, parameters, checked_step


def action(part_id):
    return inspect("three_d/gh_housing", part_id)


def geometry(part_id):
    model = checked_model(__file__, part_id, "kicad_agents/display_model_gh_housing.py")
    values = parameters(__file__, part_id)
    source = checked_step(part_id, values["sha256"])
    from .geometry import build

    return build(source, model["expected_bounds_mm"])
