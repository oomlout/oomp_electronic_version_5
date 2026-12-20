"""Reference model retained for historical rendering commands."""

from helper.three_d.common import inspect


def action(pitch):
    return inspect("three_d/open_shunt", str(pitch))


def geometry(part_id):
    if part_id not in ('2.54', '2.0', '2'):
        raise ValueError("Unsupported reference geometry")
    from .geometry import build

    return build(float(part_id))
