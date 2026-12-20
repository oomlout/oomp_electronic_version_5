from helper.dimension.preview import preview_example
from helper.dimension.primitives import (
    _add_ic_pin,
    _get_package_pin_count,
)
from helper.dimension.annotations import (
    _get_ic_dimensions_mm,
)
from helper.dimension.drawing import (
    copy,
    opsvg,
    package_token,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    return _add_ic_outline(thing, width, height, pos)


def _add_ic_outline(thing, width=24, height=16, pos=None):
    """Draw the audited IC package orientation and physical pin numbering."""
    if pos is None:
        pos = [0, 0, 0]
    package = str(package_token(thing))
    if thing.get("taxonomy_2", "") == "diode":
        package = str(thing.get("taxonomy_4", package))
    thing["diagram_pin_positions"] = []

    if thing.get("taxonomy_2", "") == "diode" and _get_package_pin_count(thing) == 2:
        body_width = max(width - 7, width * 0.62)
        body_height = height
        pad_length = max(2.5, (width - body_width) / 2 + 0.5)
        pad_width = max(1.2, height * 0.45)

        pin_positions = [
            ["1", "left", -1],
            ["2", "right", 1],
        ]
        for pin_position in pin_positions:
            pin_x = pos[0] + pin_position[2] * (body_width / 2 + pad_length / 2 - 0.25)
            _add_ic_pin(
                thing,
                pin_position[0],
                pin_position[1],
                [pin_x, pos[1], 0],
                [pad_length, pad_width, 0],
            )

        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.body",
            size=[body_width, body_height, 0],
            r=min(0.8, body_height * 0.15),
            pos=copy.deepcopy(pos),
        )

        # Pin 1 is the cathode.  The datasheet package marking is represented
        # by a single black outline line rather than a colour or filled block.
        cathode_x = pos[0] - body_width * 0.28
        opsvg.se(
            thing,
            shape="line",
            style="component.pin_one_line",
            p1=[cathode_x, pos[1] - body_height * 0.32],
            p2=[cathode_x, pos[1] + body_height * 0.32],
            pos=[0, 0, 0],
        )
        thing["diagram_outline_width"] = body_width + 2 * pad_length
        thing["diagram_outline_height"] = body_height
        return body_width, body_height

    if package == "sot_23":
        body_height = max(8, height - 2)
        if thing.get("assembly_mode", False):
            body_height = height
        body_width = body_height * 1.425 / 2.9
        overall_width = body_height * 2.6 / 2.9
        pad_length = (overall_width - body_width) / 2 + 0.5
        pad_width = max(1.0, body_height * 0.425 / 2.9)
        pin_rows = [
            ["1", "left", 0.3275],
            ["2", "left", -0.3275],
            ["3", "right", 0.0],
        ]
        overall_width = body_height * 2.6 / 2.9
        pad_length = (overall_width - body_width) / 2 + 0.5
        pad_width = max(1.0, body_height * 0.425 / 2.9)
        pin_rows = [
            ["1", "left", -0.3275],
            ["2", "left", 0.3275],
            ["3", "right", 0.0],
        ]
        for pin_row in pin_rows:
            side_sign = -1
            if pin_row[1] == "right":
                side_sign = 1
            pin_x = pos[0] + side_sign * (body_width / 2 + pad_length / 2 - 0.25)
            pin_y = pos[1] + body_height * pin_row[2]
            _add_ic_pin(
                thing,
                pin_row[0],
                pin_row[1],
                [pin_x, pin_y, 0],
                [pad_length, pad_width, 0],
            )

    elif package == "sot_523" and thing.get("taxonomy_2", "") == "transistor":
        body_height = max(8, height - 2)
        if thing.get("assembly_mode", False):
            body_height = height
        body_width = body_height * 0.775 / 1.6
        overall_width = body_height
        pad_length = (overall_width - body_width) / 2 + 0.5
        pad_width = max(0.8, body_height * 0.33 / 1.6)
        pin_rows = [
            ["1", "left", 0.30],
            ["2", "left", -0.30],
            ["3", "right", 0.0],
        ]
        overall_width = body_height
        pad_length = (overall_width - body_width) / 2 + 0.5
        pad_width = max(0.8, body_height * 0.33 / 1.6)
        pin_rows = [
            ["1", "left", -0.30],
            ["2", "left", 0.30],
            ["3", "right", 0.0],
        ]
        for pin_row in pin_rows:
            side_sign = -1
            if pin_row[1] == "right":
                side_sign = 1
            pin_x = pos[0] + side_sign * (body_width / 2 + pad_length / 2 - 0.25)
            pin_y = pos[1] + body_height * pin_row[2]
            _add_ic_pin(
                thing,
                pin_row[0],
                pin_row[1],
                [pin_x, pin_y, 0],
                [pad_length, pad_width, 0],
            )

    elif package == "sot_363_6" and thing.get("taxonomy_2", "") in (
        "transistor",
        "ic",
        "",
    ):
        # Diodes Incorporated shows the SOT363 top view with pins 1, 2, 3
        # along the bottom edge and 6, 5, 4 along the top edge.  Keep that
        # physical orientation and its 0.65 mm pitch explicit here.  SC-70-6
        # ICs share the exact same body, so they draw identically.
        body_width = max(10, width - 2)
        if thing.get("assembly_mode", False):
            body_width = width
        body_height = body_width * 1.3 / 2.15
        overall_height = body_width * 2.1 / 2.15
        pad_length = (overall_height - body_height) / 2 + 0.5
        pad_width = max(0.7, body_width * 0.25 / 2.15)
        bottom_numbers = ["1", "2", "3"]
        top_numbers = ["6", "5", "4"]
        pin_offsets = [-0.65, 0.0, 0.65]
        for side_index in range(2):
            side = ["bottom", "top"][side_index]
            numbers = [bottom_numbers, top_numbers][side_index]
            side_sign = [-1, 1][side_index]
            for pin_index in range(3):
                pin_x = pos[0] + body_width * pin_offsets[pin_index] / 2.15
                pin_y = pos[1] + side_sign * (body_height / 2 + pad_length / 2 - 0.25)
                _add_ic_pin(
                    thing,
                    numbers[pin_index],
                    side,
                    [pin_x, pin_y, 0],
                    [pad_width, pad_length, 0],
                )

    elif thing.get("taxonomy_2", "") == "diode" and package == "sot_523":
        body_height = max(8, height - 2)
        body_width = body_height * 0.8 / 1.6
        overall_width = body_height
        pad_length = (overall_width - body_width) / 2 + 0.5
        pad_width = max(1.0, body_height * 0.26)
        pin_rows = [
            ["1", "left", 0.27],
            ["2", "left", -0.27],
            ["3", "right", 0.0],
        ]
        for pin_row in pin_rows:
            side_sign = -1
            if pin_row[1] == "right":
                side_sign = 1
            pin_x = pos[0] + side_sign * (body_width / 2 + pad_length / 2 - 0.25)
            pin_y = pos[1] + body_height * pin_row[2]
            _add_ic_pin(
                thing,
                pin_row[0],
                pin_row[1],
                [pin_x, pin_y, 0],
                [pad_length, pad_width, 0],
            )

    elif package.startswith("qfn"):
        body_width = min(width - 2, height - 2)
        body_height = body_width
        pad_length = max(1.8, body_width * 0.18)
        pad_width = max(0.75, body_width * 0.09)
        edge_offset = body_width / 2
        offsets = []
        for pin_index in range(4):
            offsets.append(body_width * (-0.30 + pin_index * 0.20))

        pin_sides = [
            {"side": "left", "numbers": [13, 14, 15, 16]},
            {"side": "top", "numbers": [12, 11, 10, 9]},
            {"side": "right", "numbers": [8, 7, 6, 5]},
            {"side": "bottom", "numbers": [1, 2, 3, 4]},
        ]
        for pin_side in pin_sides:
            side = pin_side["side"]
            numbers = pin_side["numbers"]
            for pin_index in range(len(numbers)):
                if side == "left":
                    pin_pos = [pos[0] - edge_offset, pos[1] - offsets[pin_index], 0]
                    pin_size = [pad_length, pad_width, 0]
                elif side == "right":
                    pin_pos = [pos[0] + edge_offset, pos[1] - offsets[pin_index], 0]
                    pin_size = [pad_length, pad_width, 0]
                elif side == "top":
                    pin_pos = [pos[0] + offsets[pin_index], pos[1] + edge_offset, 0]
                    pin_size = [pad_width, pad_length, 0]
                else:
                    pin_pos = [pos[0] + offsets[pin_index], pos[1] - edge_offset, 0]
                    pin_size = [pad_width, pad_length, 0]
                _add_ic_pin(thing, numbers[pin_index], side, pin_pos, pin_size)

        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.body",
            size=[body_width, body_height, 0],
            r=0.7,
            pos=copy.deepcopy(pos),
        )
        # CH343P exposed pad 0 is GND.
        opsvg.se(
            thing,
            shape="rect",
            style="component.exposed_pad",
            size=[body_width * 0.44, body_height * 0.44, 0],
            pos=copy.deepcopy(pos),
        )
        thing["diagram_pin_positions"].append(
            {
                "number": "0",
                "side": "center",
                "pos": copy.deepcopy(pos),
                "size": [body_width * 0.44, body_height * 0.44, 0],
            }
        )
        _add_ic_pin_one_marker(thing, package, body_width, body_height, pos)
        thing["diagram_outline_width"] = body_width + pad_length
        thing["diagram_outline_height"] = body_height + pad_length
        return body_width, body_height

    elif package in ("updfn_8", "pdfn_8", "dfn_8") or package.startswith(
        ("dfn_", "pdfn_", "updfn_")
    ):
        # 6 x 5 mm style DFN/PDFN: four contacts per side on the two long
        # edges at a 1.27 mm pitch, with the large exposed pad between them.
        body_width = width - 2
        body_height = height - 2
        pitch_grid = 12.7
        pad_length = max(2.5, body_width * 0.06)
        pad_width = max(4.0, pitch_grid * 0.42)
        bottom_numbers = ["1", "2", "3", "4"]
        top_numbers = ["8", "7", "6", "5"]
        offsets = [
            -1.5 * pitch_grid,
            -0.5 * pitch_grid,
            0.5 * pitch_grid,
            1.5 * pitch_grid,
        ]
        scale = body_width / max(width, 1.0)
        offsets = [offset * scale for offset in offsets]
        for side_index in range(2):
            side = ["bottom", "top"][side_index]
            numbers = [bottom_numbers, top_numbers][side_index]
            side_sign = [-1, 1][side_index]
            for pin_index in range(4):
                pin_x = pos[0] + offsets[pin_index]
                pin_y = pos[1] + side_sign * (body_height / 2 + pad_length / 2 - 0.25)
                _add_ic_pin(
                    thing,
                    numbers[pin_index],
                    side,
                    [pin_x, pin_y, 0],
                    [pad_width, pad_length, 0],
                )
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.body",
            size=[body_width, body_height, 0],
            r=0.6,
            pos=copy.deepcopy(pos),
        )
        # The exposed thermal pad inside the contact row (drawn, never numbered,
        # because the matching footprint may or may not carry it as pad 9).
        opsvg.se(
            thing,
            shape="rect",
            style="component.exposed_pad",
            size=[body_width * 0.62, body_height * 0.62, 0],
            pos=copy.deepcopy(pos),
        )
        opsvg.se(
            thing,
            shape="circle",
            style="component.pin_one",
            r=1.2,
            pos=[pos[0] - body_width / 2 + 1.6, pos[1] - body_height / 2 + 1.6, 0],
        )
        thing["diagram_outline_width"] = body_width
        thing["diagram_outline_height"] = body_height + 2 * pad_length
        return body_width, body_height

    elif package.startswith("tssop_"):
        pin_count = max(_get_package_pin_count(thing), 2)
        pins_per_side = pin_count // 2
        ic_dimensions = _get_ic_dimensions_mm(thing)
        package_body_length = float(ic_dimensions.get("body_length", 5.0))
        package_body_width = float(ic_dimensions.get("body_width", 4.4))
        package_overall_width = float(ic_dimensions.get("overall_width", 6.4))
        package_pin_width = float(ic_dimensions.get("pin_width", 0.235))
        body_height = max(8, height - 2)
        if thing.get("assembly_mode", False):
            body_height = height
        body_width = body_height * package_body_width / package_body_length
        overall_width = body_height * package_overall_width / package_body_length
        pad_length = (overall_width - body_width) / 2 + 0.5
        pad_width = max(0.45, body_height * package_pin_width / package_body_length)
        left_numbers = []
        right_numbers = []
        for pin_index in range(pins_per_side):
            left_numbers.append(pin_index + 1)
            right_numbers.append(pin_count - pin_index)
        for side_index in range(2):
            side = ["left", "right"][side_index]
            numbers = [left_numbers, right_numbers][side_index]
            side_sign = [-1, 1][side_index]
            for pin_index in range(len(numbers)):
                pin_y = pos[1] + body_height * (0.5 - (pin_index + 0.5) / pins_per_side)
                pin_x = pos[0] + side_sign * (body_width / 2 + pad_length / 2 - 0.25)
                _add_ic_pin(
                    thing,
                    numbers[pin_index],
                    side,
                    [pin_x, pin_y, 0],
                    [pad_length, pad_width, 0],
                )

    elif package.startswith(("soic_", "so_", "sop_")):
        # JEDEC/Microchip narrow SOICs all use the same two long gull-wing
        # edges: pin 1 starts at the upper-left and the opposite bank counts
        # back from the highest pin.  Use the package's physical dimensions so
        # SOIC-8/14/16 (and the older SOP aliases) do not fall into the tiny,
        # generic IC fallback.
        pin_count = max(_get_package_pin_count(thing), 2)
        pins_per_side = pin_count // 2
        ic_dimensions = _get_ic_dimensions_mm(thing)
        defaults = {
            "soic_8": (4.9, 3.9, 6.0, 0.42),
            "soic_14": (8.69, 3.9, 5.99, 0.42),
            "soic_16": (9.9, 3.9, 6.04, 0.42),
            "so_16": (10.0, 4.0, 6.0, 0.42),
            "sop_16": (9.9, 3.9, 6.04, 0.406),
        }
        body_length, body_width_mm, overall_width_mm, pin_width_mm = defaults.get(
            package, (9.9, 3.9, 6.04, 0.42)
        )
        body_length = float(ic_dimensions.get("body_length", body_length))
        body_width_mm = float(ic_dimensions.get("body_width", body_width_mm))
        overall_width_mm = float(ic_dimensions.get("overall_width", overall_width_mm))
        pin_width_mm = float(ic_dimensions.get("pin_width", pin_width_mm))
        body_height = max(8, height - 2)
        if thing.get("assembly_mode", False):
            body_height = height
        body_width = body_height * body_width_mm / body_length
        overall_width = body_height * overall_width_mm / body_length
        pad_length = (overall_width - body_width) / 2 + 0.5
        pad_width = max(0.9, body_height * pin_width_mm / body_length * 1.2)
        left_numbers = list(range(1, pins_per_side + 1))
        right_numbers = list(range(pin_count, pins_per_side, -1))
        for side_index in range(2):
            side = ["left", "right"][side_index]
            numbers = [left_numbers, right_numbers][side_index]
            side_sign = [-1, 1][side_index]
            for pin_index in range(len(numbers)):
                pin_y = pos[1] + body_height * (0.5 - (pin_index + 0.5) / pins_per_side)
                pin_x = pos[0] + side_sign * (body_width / 2 + pad_length / 2 - 0.25)
                _add_ic_pin(
                    thing,
                    numbers[pin_index],
                    side,
                    [pin_x, pin_y, 0],
                    [pad_length, pad_width, 0],
                )

    elif package in ["sot_23_5", "sot_23_6"]:
        body_height = max(8, height - 2)
        ic_dimensions = thing.get("ic_dimensions_mm", {})
        package_body_length = float(ic_dimensions.get("body_length", 2.9))
        package_body_width = float(ic_dimensions.get("body_width", 1.6))
        package_overall_width = float(ic_dimensions.get("overall_width", 2.8))
        package_pin_width = float(ic_dimensions.get("pin_width", 0.375))
        body_width = body_height * package_body_width / package_body_length
        overall_width = body_height * package_overall_width / package_body_length
        pad_length = (overall_width - body_width) / 2 + 0.5
        pad_width = body_height * package_pin_width / package_body_length
        left_numbers = [1, 2, 3]
        right_numbers = [6, 5, 4]
        if package == "sot_23_5":
            right_numbers = [5, 4]
        for side_index in range(2):
            side = ["left", "right"][side_index]
            numbers = [left_numbers, right_numbers][side_index]
            side_sign = [-1, 1][side_index]
            for pin_index in range(len(numbers)):
                if len(numbers) == 3:
                    pin_y = pos[1] + body_height * (0.3275 - pin_index * 0.3275)
                else:
                    pin_y = pos[1] + body_height * [0.3275, -0.3275][pin_index]
                pin_x = pos[0] + side_sign * (body_width / 2 + pad_length / 2 - 0.25)
                _add_ic_pin(
                    thing,
                    numbers[pin_index],
                    side,
                    [pin_x, pin_y, 0],
                    [pad_length, pad_width, 0],
                )

    elif package == "tsot_23_5":
        overall_height = max(9, height - 2)
        body_height = overall_height * 1.6 / 2.7955
        body_width = body_height * 2.8955 / 1.6
        pad_length = (overall_height - body_height) / 2 + 0.5
        pad_width = body_width * 0.4295 / 2.8955
        bottom_numbers = [1, 2, 3]
        top_numbers = [5, 4]
        for pin_index in range(3):
            pin_x = pos[0] + body_width * (-0.3275 + pin_index * 0.3275)
            pin_y = pos[1] - body_height / 2 - pad_length / 2 + 0.25
            _add_ic_pin(
                thing,
                bottom_numbers[pin_index],
                "bottom",
                [pin_x, pin_y, 0],
                [pad_width, pad_length, 0],
            )
        for pin_index in range(2):
            pin_x = pos[0] + body_width * [-0.3275, 0.3275][pin_index]
            pin_y = pos[1] + body_height / 2 + pad_length / 2 - 0.25
            _add_ic_pin(
                thing,
                top_numbers[pin_index],
                "top",
                [pin_x, pin_y, 0],
                [pad_width, pad_length, 0],
            )

    else:
        body_width = width - 8
        body_height = height
        pin_count = max(_get_package_pin_count(thing), 2)
        left_pin_count = (pin_count + 1) // 2
        right_pin_count = pin_count // 2
        for side_index in range(2):
            side = ["left", "right"][side_index]
            side_sign = [-1, 1][side_index]
            side_count = [left_pin_count, right_pin_count][side_index]
            for pin_index in range(side_count):
                pin_number = pin_index + 1
                if side == "right":
                    pin_number = pin_count - pin_index
                pin_y = pos[1] + body_height * (0.5 - (pin_index + 0.5) / side_count)
                pin_x = pos[0] + side_sign * (body_width / 2 + 1.5)
                _add_ic_pin(thing, pin_number, side, [pin_x, pin_y, 0], [3.5, 1.2, 0])

    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[body_width, body_height, 0],
        r=0.8,
        pos=copy.deepcopy(pos),
    )
    _add_ic_pin_one_marker(thing, package, body_width, body_height, pos)
    thing["diagram_outline_width"] = body_width + 2 * max(
        0, (thing["diagram_pin_positions"][0]["size"][0] - 0.5)
    )
    thing["diagram_outline_height"] = body_height
    if package == "tsot_23_5":
        thing["diagram_outline_width"] = body_width
        thing["diagram_outline_height"] = body_height + 2 * pad_length
    if package == "sot_363_6" and thing.get("taxonomy_2", "") in (
        "transistor",
        "ic",
        "",
    ):
        thing["diagram_outline_width"] = body_width
        thing["diagram_outline_height"] = body_height + 2 * pad_length
    return body_width, body_height


def _add_ic_pin_one_marker(thing, package, body_width, body_height, pos):
    """Use the same basic pin-1 cue shown by each source datasheet."""
    marker_x = pos[0] - body_width / 2 + 1.1
    marker_y = pos[1] + body_height / 2 - 1.1

    if package in ["sot_23", "sot_523", "sot_363_6"]:
        # The CBI SOT-23 outline numbers pin 1 at the lower-left lead when the
        # single drain lead is on the right.  A small circle keeps that anchor
        # visible in every monochrome diagram.
        marker_x = pos[0] - body_width / 2 + 0.8
        marker_y = pos[1] - body_height / 2 + 0.8

    if package == "tsot_23_5":
        # Richtek uses a triangular corner mark beside pin 1.
        marker_x = pos[0] - body_width / 2 + 0.9
        marker_y = pos[1] - body_height / 2 + 0.9
        triangle_points = [
            [marker_x - 0.8, marker_y - 0.8],
            [marker_x - 0.8, marker_y + 0.8],
            [marker_x + 0.8, marker_y - 0.8],
        ]
        triangle_lines = [
            [triangle_points[0], triangle_points[1]],
            [triangle_points[1], triangle_points[2]],
            [triangle_points[2], triangle_points[0]],
        ]
        for triangle_line in triangle_lines:
            opsvg.se(
                thing,
                shape="line",
                style="component.pin_one_line",
                p1=triangle_line[0],
                p2=triangle_line[1],
                pos=[0, 0, 0],
            )
        return

    # WCH, CoreChips, and TI all use a circular pin-1 index cue.
    if package.startswith("qfn"):
        marker_y = pos[1] - body_height / 2 + 1.1
    opsvg.se(
        thing,
        shape="circle",
        style="component.pin_one",
        r=0.65,
        pos=[marker_x, marker_y, 0],
    )
