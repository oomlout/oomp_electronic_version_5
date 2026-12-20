from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    _add_ic_outline,
    copy,
    opsvg,
    package_token,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    size = str(package_token(thing))
    if (
        thing.get("zcode_part_source")
        and thing.get("diagram_evidence")
        and thing.get("manufacturer") == "YAGEO"
        and str(thing.get("part_number_manufacturer", "")).startswith("YC164-")
        and size == "4_x_0603_convex"
    ):
        return _add_yc164_array_outline(thing, width=width, height=height, pos=pos)
    return _add_ic_outline(thing, width=width, height=height, pos=pos)


def _add_yc164_array_outline(thing, width, height, pos=None):
    """YC164 convex array top view, from YAGEO YC/TC V.11 pp. 5–6.

    The pitch is 0.80 mm, terminal width H is 0.65 mm and end-band depth
    0.30 mm on the 3.20 × 1.60 mm nominal body. Numbering follows the
    manufacturer's illustrated pairs; the symmetric package has no pin-one mark.
    """
    pos = [0, 0, 0] if pos is None else copy.deepcopy(pos)
    opsvg.se(
        thing,
        shape="rect",
        style="component.body",
        size=[width, height, 0],
        pos=copy.deepcopy(pos),
    )
    terminal_width = width * (0.65 / 3.20)
    terminal_depth = height * (0.30 / 1.60)
    pitch = width * (0.80 / 3.20)
    thing["diagram_pin_positions"] = []
    for index in range(4):
        x = pos[0] + (index - 1.5) * pitch
        for side, number in ((-1, index + 1), (1, index + 5)):
            terminal_pos = [x, pos[1] + side * (height - terminal_depth) / 2, 0]
            terminal_size = [terminal_width, terminal_depth, 0]
            opsvg.se(
                thing,
                shape="rect",
                style="component.terminal",
                css_class="pad",
                size=terminal_size,
                pos=terminal_pos,
            )
            thing["diagram_pin_positions"].append(
                {
                    "number": str(number),
                    "side": "bottom" if side < 0 else "top",
                    "pos": terminal_pos,
                    "size": terminal_size,
                }
            )
    return width, height
