from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    opsvg,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[width, height, 0],
        r=1,
        pos=pos or [0, 0, 0],
    )
    return width, height
