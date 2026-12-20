from helper.dimension.preview import preview_example
from helper.dimension.primitives import (
    _add_ic_pin,
    _get_package_pin_count,
)
from helper.dimension.drawing import (
    _add_resistor_outline,
    copy,
    opsvg,
    package_token,
)


def action(thing, width=22, height=10, pos=None):
    """Append the outline to the shared drawing and return its extents."""
    thing.setdefault("svg_components", [])
    return _add_led_outline(thing, width, height, pos)


def _add_led_outline(thing, width=22, height=12, pos=None):
    if pos is None:
        pos = [0, 0, 0]
    size = str(package_token(thing))

    if size in ["3_mm", "5_mm", "10_mm"]:
        diameter = min(width - 8, height)
        lead_lines = [
            [[-diameter / 2, 0], [-width / 2, 0]],
            [[diameter / 2, 0], [width / 2, 0]],
        ]
        for lead_line in lead_lines:
            opsvg.se(
                thing,
                shape="line",
                style="component.pin",
                p1=lead_line[0],
                p2=lead_line[1],
                pos=copy.deepcopy(pos),
            )
        opsvg.se(
            thing,
            shape="circle",
            style="component.lens",
            r=diameter / 2,
            pos=copy.deepcopy(pos),
        )
        return width, diameter

    if size == "filament_3_volt":
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.lens",
            size=[width, max(3, height / 3), 0],
            r=1.5,
            pos=copy.deepcopy(pos),
        )
        return width, max(3, height / 3)

    if size.startswith("strip_"):
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.body",
            size=[width, height, 0],
            r=1,
            pos=copy.deepcopy(pos),
        )
        led_x_positions = [-width * 0.3, -width * 0.1, width * 0.1, width * 0.3]
        for led_x in led_x_positions:
            led_pos = copy.deepcopy(pos)
            led_pos[0] += led_x
            opsvg.se(
                thing,
                shape="circle",
                style="component.lens",
                r=min(2.1, height / 4),
                pos=led_pos,
            )
        return width, height

    # Addressable LEDs are real multi-pin packages: the SK6812SIDE-A carries
    # a single row of pads along its bottom edge, and the PLCC4-style
    # WS2812B / SK6812MINI-E bodies put two pads on each of the long sides.
    # Their numbering follows the KiCad footprints (1,2 down the left, 3,4 up
    # the right), so the drawn pads match the physical part pin for pin.
    pin_count = _get_package_pin_count(thing)
    if pin_count >= 4:
        thing["diagram_pin_positions"] = []
        if "side_view" in size:
            body_width = width - 2
            body_height = height - 2
            pad_length = max(1.5, body_width * 0.06)
            pad_width = max(2.0, body_width / (pin_count * 2.4))
            row_span = body_width - pad_width
            for index in range(pin_count):
                # SK6812SIDE-A's bottom-view drawing numbers its four
                # gull-wing contacts from left to right: 1 DIN, 2 VDD,
                # 3 DOUT, 4 GND.  Keep the unusual side-emitter lead row
                # visibly distinct from the two-sided PLCC4 layout below.
                pin_x = (
                    pos[0]
                    - body_width / 2
                    + pad_width / 2
                    + (row_span * index / max(pin_count - 1, 1))
                )
                pin_y = pos[1] - body_height / 2 - pad_length / 2 + 0.25
                _add_ic_pin(
                    thing,
                    str(index + 1),
                    "bottom",
                    [pin_x, pin_y, 0],
                    [pad_width, pad_length, 0],
                )
            opsvg.se(
                thing,
                shape="rounded_rectangle",
                style="component.body",
                size=[body_width, body_height, 0],
                r=0.8,
                pos=copy.deepcopy(pos),
            )
            # Side-view emitters shine out of a light window on the front face.
            window_pos = copy.deepcopy(pos)
            opsvg.se(
                thing,
                shape="rect",
                style="component.lens",
                size=[body_width * 0.55, body_height * 0.42, 0],
                pos=window_pos,
            )
            opsvg.se(
                thing,
                shape="circle",
                style="component.pin_one",
                r=1.0,
                pos=[pos[0] - body_width / 2 + 1.2, pos[1] + body_height / 2 - 1.2, 0],
            )
            thing["diagram_outline_width"] = body_width
            thing["diagram_outline_height"] = body_height + pad_length
            return body_width, body_height + pad_length

        if str(thing.get("taxonomy_7", "")) == "sk6812mini_e":
            # SK6812MINI-E: the datasheet body is 3.2 x 2.8 mm and the
            # solder contacts project as two short, broad wings on each
            # side. The old generic PLCC4 drawer lost that stepped profile.
            scale = min((width * 0.82) / 5.88, (height * 0.82) / 2.8)
            body_width = 3.2 * scale
            body_height = 2.8 * scale
            tab_length = 1.34 * scale
            tab_height = 0.68 * scale
            tab_y = 0.68 * scale
            for pin_index, number in enumerate(["1", "2"]):
                pin_y = pos[1] - tab_y if pin_index == 0 else pos[1] + tab_y
                _add_ic_pin(
                    thing,
                    number,
                    "left",
                    [pos[0] - body_width / 2 - tab_length / 2, pin_y, 0],
                    [tab_length, tab_height, 0],
                )
            for pin_index, number in enumerate(["4", "3"]):
                pin_y = pos[1] - tab_y if pin_index == 0 else pos[1] + tab_y
                _add_ic_pin(
                    thing,
                    number,
                    "right",
                    [pos[0] + body_width / 2 + tab_length / 2, pin_y, 0],
                    [tab_length, tab_height, 0],
                )
            opsvg.se(
                thing,
                shape="rounded_rectangle",
                style="component.body",
                size=[body_width, body_height, 0],
                r=min(body_width, body_height) * 0.12,
                pos=copy.deepcopy(pos),
            )
            opsvg.se(
                thing,
                shape="circle",
                style="component.pin_one",
                r=min(body_width, body_height) * 0.09,
                pos=[
                    pos[0] - body_width / 2 + body_width * 0.18,
                    pos[1] - body_height / 2 + body_height * 0.18,
                    0,
                ],
            )
            thing["diagram_outline_width"] = body_width + 2 * tab_length
            thing["diagram_outline_height"] = body_height
            return body_width, body_height

        body_width = width - 2
        body_height = height - 2
        pads_per_side = pin_count // 2
        pad_length = max(2.0, body_width * 0.075)
        pad_height = max(2.0, body_height / (pads_per_side * 2.6))
        left_numbers = [str(index + 1) for index in range(pads_per_side)]
        right_numbers = [str(pin_count - index) for index in range(pads_per_side)]
        for side_index in range(2):
            side = ["left", "right"][side_index]
            numbers = [left_numbers, right_numbers][side_index]
            side_sign = [-1, 1][side_index]
            for pin_index in range(pads_per_side):
                pin_x = pos[0] + side_sign * (body_width / 2 + pad_length / 2 - 0.25)
                pin_y = pos[1] + body_height * (0.5 - (pin_index + 0.5) / pads_per_side)
                _add_ic_pin(
                    thing,
                    numbers[pin_index],
                    side,
                    [pin_x, pin_y, 0],
                    [pad_length, pad_height, 0],
                )
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.body",
            size=[body_width, body_height, 0],
            r=min(1.2, body_width * 0.06),
            pos=copy.deepcopy(pos),
        )
        # Keep the package body open for the pin-labelled RGB/addressable LED
        # diagrams.  The old central lens circle read like an extra pad and
        # obscured the value/pin information; the physical body outline is the
        # more useful common rendering for these multi-pad devices.
        opsvg.se(
            thing,
            shape="circle",
            style="component.pin_one",
            r=1.0,
            pos=[pos[0] - body_width / 2 + 1.2, pos[1] - body_height / 2 + 1.2, 0],
        )
        thing["diagram_outline_width"] = body_width + 2 * pad_length
        thing["diagram_outline_height"] = body_height
        return body_width, body_height

    _add_resistor_outline(
        thing,
        body_width=width,
        body_height=height,
        pos=pos,
    )
    opsvg.se(
        thing,
        shape="circle",
        style="component.lens",
        r=min(3.2, height / 3),
        pos=copy.deepcopy(pos),
    )
    polarity_pos = copy.deepcopy(pos)
    polarity_pos[0] -= width * 0.23
    opsvg.se(
        thing,
        shape="line",
        style="component.pin",
        p1=[0, -height * 0.3],
        p2=[0, height * 0.3],
        pos=polarity_pos,
    )
    thing["diagram_orientation_anchor"] = {
        "pos": copy.deepcopy(polarity_pos),
        "identifiers": ["C"],
    }
    return width, height
