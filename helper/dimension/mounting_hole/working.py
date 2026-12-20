from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    copy,
    opsvg,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    return _add_mounting_hole_outline(thing, width, height, pos)


def _add_mounting_hole_outline(thing, width=16, height=16, pos=None):
    """Draw a mounting hole using its explicit round/slot and plating style."""
    if pos is None:
        pos = [0, 0, 0]

    hole_style = str(thing.get("hole_style", thing.get("taxonomy_4", "round")))
    hole_plating = str(thing.get("hole_plating", thing.get("taxonomy_5", "unplated")))
    hole_size_mm = thing.get("hole_size_mm", {})

    physical_x = float(hole_size_mm.get("x", 1.0))
    physical_y = float(hole_size_mm.get("y", physical_x))
    drawing_x = float(width)
    drawing_y = float(height)

    if not thing.get("assembly_mode", False):
        scale = min(
            float(width) / max(physical_x, 0.01), float(height) / max(physical_y, 0.01)
        )
        drawing_x = physical_x * scale
        drawing_y = physical_y * scale

    if hole_plating == "plated":
        if hole_style == "slot":
            _add_slot_outline(thing, drawing_x, drawing_y, "component.body", pos)
        else:
            opsvg.se(
                thing,
                shape="circle",
                style="component.body",
                r=min(drawing_x, drawing_y) / 2,
                pos=copy.deepcopy(pos),
            )

        # A second concentric outline is the deliberately monochrome plating
        # cue.  The exact drill size remains in hole_size_mm and project data.
        drawing_x *= 0.72
        drawing_y *= 0.72

    if hole_style == "slot":
        _add_slot_outline(thing, drawing_x, drawing_y, "component.hole", pos)
    else:
        opsvg.se(
            thing,
            shape="circle",
            style="component.hole",
            r=min(drawing_x, drawing_y) / 2,
            pos=copy.deepcopy(pos),
        )
    return width, height


def _add_slot_outline(thing, width, height, style, pos):
    """Two visible end circles joined by straight sides, never an ellipse.

    The SVG framework's slot width is the distance BETWEEN circle centres;
    our hole sizes are the full outside dimensions, including both caps.
    """
    diameter = min(width, height)
    centre_spacing = max(width, height) - diameter
    rotation = 90 if height > width else 0
    opsvg.se(
        thing,
        shape="slot",
        style=style,
        r=diameter / 2,
        w=centre_spacing,
        rot=[0, 0, rotation],
        pos=copy.deepcopy(pos),
    )
    # The continuous slot is the cutout boundary. Show its two generating
    # circles as well, so an elongated hole doesn't read as a stretched oval.
    # Only the drill gets these construction outlines, not the plating ring.
    if style == "component.hole" and centre_spacing > 0:
        for direction in [-1, 1]:
            circle_pos = copy.deepcopy(pos)
            axis = 1 if height > width else 0
            circle_pos[axis] += direction * centre_spacing / 2
            opsvg.se(
                thing,
                shape="circle",
                style=style,
                r=diameter / 2,
                pos=circle_pos,
                color="none",
            )
