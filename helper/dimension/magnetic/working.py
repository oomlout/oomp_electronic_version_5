from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    _add_resistor_outline,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    style = (
        "component.body_dark"
        if thing.get("taxonomy_2") == "ferrite_bead"
        else "component.body"
    )
    return _add_resistor_outline(thing, width, height, pos, body_style=style)
