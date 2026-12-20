from helper.dimension.preview import preview_example
from helper.dimension.texts import (
    _get_pin_label_map,
)
from helper.dimension.drawing import (
    copy,
    opsvg,
    package_token,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    return _add_display_outline(thing, width, height, pos)


def _add_display_outline(thing, width=30, height=16, pos=None):
    if pos is None:
        pos = [0, 0, 0]

    display_type = str(package_token(thing))
    dimensions = thing.get("display_dimensions_mm", {})
    if display_type == "tft" and isinstance(dimensions, dict) and len(dimensions) > 0:
        body_width_mm = float(dimensions.get("body_width", 34.6))
        body_height_mm = float(dimensions.get("body_height", 47.8))

        # The ordinary part diagrams fit the real portrait outline inside the
        # supplied box.  Assembly mode already supplies a physical 10x mm box,
        # so it must remain exactly one-to-one with the board footprint.
        drawing_width = float(width)
        drawing_height = float(height)
        if not thing.get("assembly_mode", False):
            scale = min(
                float(width) / max(body_width_mm, 0.01),
                float(height) / max(body_height_mm, 0.01),
            )
            drawing_width = body_width_mm * scale
            drawing_height = body_height_mm * scale

        scale_x = drawing_width / max(body_width_mm, 0.01)
        scale_y = drawing_height / max(body_height_mm, 0.01)
        corner_radius = min(drawing_width, drawing_height) * 0.035
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.body",
            size=[drawing_width, drawing_height, 0],
            r=corner_radius,
            pos=copy.deepcopy(pos),
        )

        active_width = float(dimensions.get("active_width", 30.6)) * scale_x
        active_height = float(dimensions.get("active_height", 40.8)) * scale_y
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.screen",
            size=[active_width, active_height, 0],
            r=corner_radius * 0.6,
            pos=copy.deepcopy(pos),
        )

        # QT200H1201 flex contacts, in the same local coordinate system as the
        # KiCad footprint.  Keeping these simple constants visible makes later
        # display variants straightforward to edit from their datasheets.
        pin_pitch_mm = float(dimensions.get("fpc_pin_pitch", 0.8))
        pad_width_mm = float(dimensions.get("fpc_pad_width", 0.6))
        pad_length_mm = float(dimensions.get("fpc_pad_length", 2.55))
        pin_one_x_mm = 6.3
        pin_y_mm = -7.825
        pin_labels = _get_pin_label_map(thing)
        thing["diagram_pin_positions"] = []
        for pin_index in range(12):
            pin_number = str(pin_index + 1)
            pin_x_mm = pin_one_x_mm - pin_index * pin_pitch_mm
            pin_pos = [
                pos[0] + pin_x_mm * scale_x,
                pos[1] + pin_y_mm * scale_y,
                0,
            ]
            pin_size = [pad_width_mm * scale_x, pad_length_mm * scale_y, 0]
            opsvg.se(
                thing,
                shape="rect",
                style="component.pad",
                css_class="pad",
                size=copy.deepcopy(pin_size),
                pos=copy.deepcopy(pin_pos),
            )
            thing["diagram_pin_positions"].append(
                {
                    "number": pin_number,
                    "label": pin_labels.get(pin_number, f"pin {pin_number}"),
                    "side": "bottom",
                    "pos": copy.deepcopy(pin_pos),
                    "size": copy.deepcopy(pin_size),
                }
            )

        pin_one_pos = copy.deepcopy(thing["diagram_pin_positions"][0]["pos"])
        thing["diagram_orientation_anchor"] = {
            "pos": pin_one_pos,
            "identifiers": ["1"],
        }
        thing["diagram_outline_width"] = drawing_width
        thing["diagram_outline_height"] = drawing_height
        return drawing_width, drawing_height

    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[width, height, 0],
        r=1.5,
        pos=copy.deepcopy(pos),
    )
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.screen",
        size=[width - 6, height - 6, 0],
        r=1,
        pos=copy.deepcopy(pos),
    )
    return width, height
