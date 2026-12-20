from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    copy,
    opsvg,
)


def action(thing, width=22, height=10, pos=None):
    """Append the outline to the shared drawing and return its extents."""
    thing.setdefault("svg_components", [])
    return _add_resistor_outline(thing, width, height, pos)


def _add_resistor_outline(
    thing,
    body_width=22,
    body_height=10,
    pos=None,
    body_style="component.body",
):
    """Draw the resistor body and its two surface-mount end terminals."""
    if pos is None:
        pos = [0, 0, 0]

    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style=body_style,
        size=[body_width, body_height, 0],
        r=1.2,
        pos=copy.deepcopy(pos),
    )

    terminal_width = 3
    if thing.get("assembly_mode", False):
        # Assembly drawings use a ten-times drawing grid.  Keeping this as a
        # simple proportion makes small package terminals readable without
        # changing the physical aspect ratio of the finished SVG.
        terminal_width = max(0.6, body_width * 0.18)
    # Two explicit sides keep this easy to edit for other two-pin parts.
    thing["diagram_pin_positions"] = []
    sides = [-1, 1]
    for side_index in range(len(sides)):
        side = sides[side_index]
        terminal_pos = copy.deepcopy(pos)
        terminal_pos[0] += side * (body_width / 2 - terminal_width / 2)
        opsvg.se(
            thing,
            shape="rect",
            style="component.terminal",
            css_class="pad",
            size=[terminal_width, body_height, 0],
            pos=terminal_pos,
        )
        thing["diagram_pin_positions"].append(
            {
                "number": str(side_index + 1),
                "side": "left" if side < 0 else "right",
                "pos": copy.deepcopy(terminal_pos),
                "size": [terminal_width, body_height, 0],
            }
        )

    return body_width, body_height


def _smd_resistor_marking(thing):
    """Return the familiar three-character SMD resistor marking."""
    raw = str(thing.get("taxonomy_4", "")).strip().removesuffix("_ohm")
    if raw == "":
        return ""
    try:
        value = float(raw.replace("_", "."))
    except ValueError:
        return ""
    if value == 0:
        return "000"
    if value < 10:
        return f"{value:g}".replace(".", "R")
    exponent = 0
    scaled = value
    while scaled >= 100:
        scaled /= 10
        exponent += 1
    while scaled < 10:
        scaled *= 10
        exponent -= 1
    digits = int(round(scaled))
    if digits >= 100:
        digits //= 10
        exponent += 1
    return f"{digits:02d}{exponent}"
