from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    copy,
    opsvg,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    return _add_wire_outline(thing, width, height, pos)


def _add_wire_outline(thing, width=32, height=10, pos=None):
    if pos is None:
        pos = [0, 0, 0]
    wire_points = [
        [-width / 2 + 3, 0],
        [-width / 6, height / 4],
        [width / 6, -height / 4],
        [width / 2 - 3, 0],
    ]
    for index in range(len(wire_points) - 1):
        opsvg.se(
            thing,
            shape="line",
            style="component.pin",
            p1=wire_points[index],
            p2=wire_points[index + 1],
            pos=copy.deepcopy(pos),
        )
    for side in [-1, 1]:
        end_pos = copy.deepcopy(pos)
        end_pos[0] += side * (width / 2 - 1.5)
        opsvg.se(
            thing,
            shape="circle",
            style="component.pad",
            css_class="pad",
            r=1.5,
            pos=end_pos,
        )
    return width, height
