from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    copy,
    opsvg,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    return _add_breadboard_outline(thing, width, height, pos)


def _add_breadboard_outline(thing, width=32, height=16, pos=None):
    if pos is None:
        pos = [0, 0, 0]
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[width, height, 0],
        r=1.5,
        pos=copy.deepcopy(pos),
    )
    columns = 12
    rows = 4
    for column in range(columns):
        for row in range(rows):
            hole_pos = copy.deepcopy(pos)
            hole_pos[0] += -width * 0.42 + column * width * 0.84 / (columns - 1)
            hole_pos[1] += -height * 0.3 + row * height * 0.6 / (rows - 1)
            opsvg.se(
                thing, shape="circle", style="component.hole", r=0.45, pos=hole_pos
            )
    return width, height
