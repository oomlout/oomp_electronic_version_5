from helper.dimension.preview import preview_example
from helper.dimension.primitives import (
    _add_ic_pin,
)
from helper.dimension.drawing import (
    copy,
    opsvg,
    package_token,
)


def action(thing, width=22, height=10, pos=None):
    """Append the outline to the shared drawing and return its extents."""
    thing.setdefault("svg_components", [])
    return _add_populated_package_outline(thing, width, height, pos)


def _add_populated_package_outline(thing, width, height, pos=None):
    """Draw verified millimetre geometry from plain populate rows, at one scale."""
    pos = pos or [0, 0, 0]
    drawing = thing["package_drawing"]
    overall_width, overall_height = drawing["overall"]
    scale = min(width / overall_width, height / overall_height)
    body_width, body_height = drawing["body"]
    # Dense physical pins need a fine display outline. Assembly drawings keep
    # the shared assembly stylesheet unchanged (common line thickness in mm).
    if not thing.get("assembly_mode") and "styles" in thing:
        for style_name in ["component.body", "component.pad", "component.pin_one"]:
            thing["styles"][style_name]["stroke_width"] = min(0.3, 0.08 * scale)
    thing["diagram_pin_positions"] = []
    opsvg.se(
        thing,
        shape="rect",
        style="component.body",
        size=[body_width * scale, body_height * scale, 0],
        pos=[
            pos[0] + float(drawing.get("body_offset", [0.0, 0.0])[0]) * scale,
            pos[1] + float(drawing.get("body_offset", [0.0, 0.0])[1]) * scale,
            0,
        ],
    )
    # Optional shield/actuator outlines: x, y, width, height in physical mm.
    for x, y, w, h in drawing.get("boxes", []):
        opsvg.se(
            thing,
            shape="rect",
            style="component.body",
            size=[w * scale, h * scale, 0],
            pos=[pos[0] + x * scale, pos[1] + y * scale, 0],
        )
    for x, y, radius in drawing.get("circles", []):
        opsvg.se(
            thing,
            shape="circle",
            style="component.body",
            r=radius * scale,
            pos=[pos[0] + x * scale, pos[1] + y * scale, 0],
        )
    for number, side, x, y, w, h in drawing["pins"]:
        pin_pos = [pos[0] + x * scale, pos[1] + y * scale, 0]
        pin_size = [w * scale, h * scale, 0]
        is_header = (
            str(thing.get("taxonomy_2", "")) == "connector"
            and str(package_token(thing)) == "header"
        )
        if is_header and str(number) != "1":
            opsvg.se(
                thing,
                shape="circle",
                style="component.pad",
                css_class="pad",
                r=min(pin_size[0], pin_size[1]) / 2,
                pos=copy.deepcopy(pin_pos),
            )
            thing["diagram_pin_positions"].append(
                {
                    "number": str(number),
                    "side": side,
                    "pos": copy.deepcopy(pin_pos),
                    "size": copy.deepcopy(pin_size),
                }
            )
        else:
            _add_ic_pin(thing, number, side, pin_pos, pin_size)
    if thing["diagram_pin_positions"]:
        first_pin = thing["diagram_pin_positions"][0]
        thing["diagram_orientation_anchor"] = {
            "pos": copy.deepcopy(first_pin["pos"]),
            "identifiers": [str(first_pin["number"])],
        }
    if drawing.get("pin_one") and not (
        str(thing.get("taxonomy_2", "")) == "connector"
        and str(package_token(thing)) == "header"
    ):
        x, y = drawing["pin_one"]
        opsvg.se(
            thing,
            shape="circle",
            style="component.pin_one",
            r=0.12 * scale,
            pos=[pos[0] + x * scale, pos[1] + y * scale, 0],
        )
    thing["diagram_outline_width"] = overall_width * scale
    thing["diagram_outline_height"] = overall_height * scale
    return body_width * scale, body_height * scale
