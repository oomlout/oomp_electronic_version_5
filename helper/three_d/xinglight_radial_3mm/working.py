"""Reference model retained for historical rendering commands."""

from helper.three_d.common import inspect


def action():
    return inspect("three_d/xinglight_radial_3mm", "original")


def geometry(part_id):
    if part_id not in ('original',):
        raise ValueError("Unsupported reference geometry")
    from .geometry import build

    return build()
