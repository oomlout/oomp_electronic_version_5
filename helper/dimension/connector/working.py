from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    _add_254_header_physical_outline,
    _header_dimensions,
    _is_254_mm_through_hole_header,
    copy,
    opsvg,
    package_token,
)
from helper.dimension.primitives import (
    _add_ic_pin,
    _get_number_from_taxonomy,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    return _add_connector_outline(thing, width, height, pos)


def _add_connector_outline(thing, width=30, height=16, pos=None):
    if pos is None:
        pos = [0, 0, 0]
    connector_type = str(package_token(thing))
    pin_count = _get_number_from_taxonomy(thing, ["taxonomy_5", "taxonomy_6"])

    if _is_254_mm_through_hole_header(thing):
        return _add_254_header_physical_outline(
            thing, width=width, height=height, pos=pos
        )

    if connector_type == "usb_a":
        return _add_usb_a_connector_outline(thing, width=width, height=height, pos=pos)
    if connector_type == "usb_c":
        return _add_usb_c_connector_outline(thing, width=width, height=height, pos=pos)

    if (
        connector_type == "easyc"
        and str(thing.get("taxonomy_4", "")) == "1_25_mm_pitch"
    ):
        dimensions = thing.get("connector_dimensions_mm", {})
        housing_width = float(dimensions.get("housing_width", 8.25))
        housing_depth = float(dimensions.get("housing_depth", 3.75))
        pitch = float(dimensions.get("pitch", 1.25))
        pin_count = max(pin_count, 4)
        scale = min(width / (housing_width + 2.0), height / (housing_depth + 2.0))
        body_width = housing_width * scale
        body_height = housing_depth * scale
        body_pos = [pos[0], pos[1] - 0.15 * scale, 0]
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.body",
            size=[body_width, body_height, 0],
            r=min(body_width, body_height) * 0.08,
            pos=body_pos,
        )
        pin_span = (pin_count - 1) * pitch * scale
        pin_width = max(0.55, 0.7 * scale)
        pin_length = max(1.5, 1.2 * scale)
        thing["diagram_pin_positions"] = []
        for pin_index in range(pin_count):
            pin_x = pos[0] - pin_span / 2 + pin_index * pitch * scale
            pin_y = pos[1] + body_height / 2 + pin_length / 2 - 0.05 * scale
            _add_ic_pin(
                thing,
                str(pin_index + 1),
                "bottom",
                [pin_x, pin_y, 0],
                [pin_width, pin_length, 0],
            )
        shoulder_width = max(0.45, 0.55 * scale)
        shoulder_height = max(1.0, 1.5 * scale)
        for shoulder_x in [
            pos[0] - body_width / 2 + shoulder_width / 2,
            pos[0] + body_width / 2 - shoulder_width / 2,
        ]:
            opsvg.se(
                thing,
                shape="rect",
                style="component.body_dark",
                size=[shoulder_width, shoulder_height, 0],
                pos=[shoulder_x, pos[1] + body_height / 2 - shoulder_height / 2, 0],
            )
        thing["diagram_outline_width"] = body_width
        thing["diagram_outline_height"] = body_height + pin_length
        return body_width, body_height + pin_length

    if connector_type == "header":
        pin_count = max(pin_count, 1)
        header_height = width
        header_width = min(8, max(4, height * 0.35))
        if thing.get("assembly_mode", False):
            header_width = height
        pin_spacing = header_height / pin_count
        body_left = pos[0] - header_width / 2
        body_right = pos[0] + header_width / 2
        body_bottom = pos[1] - header_height / 2
        body_top = pos[1] + header_height / 2
        # KiCad's PinHeader_1xNN_P2.54mm_Vertical F.Fab outline is a square
        # plastic strip with a small chamfer at the pin-1 end, not a large
        # central notch.  Keep the chamfer subtle so a one-pin part does not
        # turn into a triangle while preserving the orientation cue.
        chamfer = min(header_width * 0.22, pin_spacing * 0.42) if pin_count > 0 else 0
        opsvg.se(
            thing,
            shape="polygon",
            style="component.body_dark",
            points=[
                [body_left + chamfer, body_top],
                [body_right, body_top],
                [body_right, body_bottom],
                [body_left, body_bottom],
                [body_left, body_top - chamfer],
            ],
            pos=[0, 0, 0],
        )
        diagram_pin_positions = []
        for pin_index in range(pin_count):
            pin_pos = copy.deepcopy(pos)
            pin_pos[1] += header_height / 2 - pin_spacing / 2 - pin_index * pin_spacing
            pin_square = min(1.8, pin_spacing * 0.5)
            hole_square = min(3.2, pin_spacing * 0.7)
            if thing.get("assembly_mode", False):
                header_dimensions = thing.get("header_dimensions_mm", {})
                pin_square = float(header_dimensions.get("pin_square", 0.64)) * 10
                hole_square = float(header_dimensions.get("hole_square", 0.95)) * 10
            # A real header shows the square socket with the metal pin sitting
            # inside it.
            if pin_index == 0:
                opsvg.se(
                    thing,
                    shape="rect",
                    style="component.hole",
                    size=[hole_square, hole_square, 0],
                    pos=pin_pos,
                )
            else:
                opsvg.se(
                    thing,
                    shape="circle",
                    style="component.hole",
                    r=hole_square / 2,
                    pos=pin_pos,
                )
            opsvg.se(
                thing,
                shape="rect",
                style="component.terminal",
                css_class="pad",
                size=[pin_square, pin_square, 0],
                pos=pin_pos,
            )
            diagram_pin_positions.append(
                {
                    "number": str(pin_index + 1),
                    "side": "header",
                    "pos": copy.deepcopy(pin_pos),
                    "size": [pin_square, pin_square, 0],
                }
            )
        thing["diagram_pin_positions"] = diagram_pin_positions
        thing["diagram_outline_width"] = header_width
        return header_width, header_height

    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[width, height, 0],
        r=2,
        pos=copy.deepcopy(pos),
    )
    opening_width = width - 6
    opening_height = height - 6
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body_dark",
        size=[opening_width, opening_height, 0],
        r=1.5,
        pos=copy.deepcopy(pos),
    )
    visible_contacts = min(max(pin_count, 4), 16)
    contact_spacing = opening_width / (visible_contacts + 1)
    for contact_index in range(visible_contacts):
        contact_pos = copy.deepcopy(pos)
        contact_pos[0] += -opening_width / 2 + contact_spacing * (contact_index + 1)
        opsvg.se(
            thing,
            shape="line",
            style="component.terminal",
            p1=[0, -opening_height * 0.28],
            p2=[0, opening_height * 0.28],
            pos=contact_pos,
        )
    return width, height


def _add_usb_a_connector_outline(thing, width=30, height=16, pos=None):
    """Draw the 912-121A2023S10100 top view from its mechanical sheet."""
    if pos is None:
        pos = [0, 0, 0]

    dimensions = thing.get("connector_dimensions_mm", {})
    overall_width = float(dimensions.get("overall_width", 14.3))
    shell_width_mm = float(dimensions.get("shell_width", 13.1))
    shell_width = width * shell_width_mm / overall_width
    shell_height = height

    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[shell_width, shell_height, 0],
        r=min(shell_width * 0.035, shell_height * 0.08),
        pos=copy.deepcopy(pos),
    )

    # The two side ears represent the two shell retention legs in the PCB
    # layout.  They stay inside the 14.30 mm overall envelope.
    thing["diagram_pin_positions"] = []
    shell_mount_positions = [-1, 1]
    for mount_index in range(len(shell_mount_positions)):
        side = shell_mount_positions[mount_index]
        mount_pos = copy.deepcopy(pos)
        mount_width = width - shell_width
        mount_pos[0] += side * (width / 2 - mount_width / 2)
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[mount_width, shell_height * 0.34, 0],
            pos=mount_pos,
        )
        thing["diagram_pin_positions"].append(
            {
                "number": str(mount_index + 5),
                "side": "shell",
                "pos": copy.deepcopy(mount_pos),
                "size": [mount_width, shell_height * 0.34, 0],
            }
        )

    # Four 1.00 mm contacts on 2.00 mm pitch leave the rear of the shell.
    contact_count = int(dimensions.get("contact_count", 4))
    contact_pitch_ratio = float(dimensions.get("contact_pitch", 2.0)) / shell_width_mm
    contact_width_ratio = float(dimensions.get("contact_width", 1.0)) / shell_width_mm
    for contact_index in range(contact_count):
        contact_pos = copy.deepcopy(pos)
        contact_pos[0] += (
            (contact_index - (contact_count - 1) / 2)
            * shell_width
            * contact_pitch_ratio
        )
        contact_pos[1] += shell_height * 0.43
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[shell_width * contact_width_ratio, shell_height * 0.14, 0],
            pos=contact_pos,
        )
        thing["diagram_pin_positions"].append(
            {
                "number": str(contact_index + 1),
                "side": "contact",
                "pos": copy.deepcopy(contact_pos),
                "size": [shell_width * contact_width_ratio, shell_height * 0.14, 0],
            }
        )

    # The two spring windows are the strongest identifying feature in the
    # datasheet top view.  Each has two simple retaining bars.
    window_x_positions = [-shell_width * 0.24, shell_width * 0.24]
    for window_x in window_x_positions:
        window_pos = copy.deepcopy(pos)
        window_pos[0] += window_x
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.hole",
            size=[shell_width * 0.22, shell_height * 0.30, 0],
            r=min(shell_width, shell_height) * 0.04,
            pos=window_pos,
        )
        bar_y_positions = [-shell_height * 0.035, shell_height * 0.035]
        for bar_y in bar_y_positions:
            bar_pos = copy.deepcopy(window_pos)
            bar_pos[1] += bar_y
            opsvg.se(
                thing,
                shape="line",
                style="component.pin",
                p1=[-shell_width * 0.075, 0],
                p2=[shell_width * 0.075, 0],
                pos=bar_pos,
            )

    # Front opening and tongue make the outline read as a USB-A receptacle.
    opening_pos = copy.deepcopy(pos)
    opening_pos[1] -= shell_height * 0.28
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.hole",
        size=[shell_width * 0.78, shell_height * 0.20, 0],
        r=shell_height * 0.06,
        pos=opening_pos,
    )
    tongue_pos = copy.deepcopy(opening_pos)
    tongue_pos[1] -= shell_height * 0.015
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[shell_width * 0.62, shell_height * 0.075, 0],
        r=shell_height * 0.025,
        pos=tongue_pos,
    )

    pin_one_pos = copy.deepcopy(pos)
    pin_one_pos[0] -= shell_width * 0.34
    pin_one_pos[1] += shell_height * 0.30
    opsvg.se(
        thing,
        shape="circle",
        style="component.pin_one",
        r=min(width, height) * 0.035,
        pos=pin_one_pos,
    )
    thing["diagram_orientation_anchor"] = {
        "pos": copy.deepcopy(pin_one_pos),
        "identifiers": ["VBUS", "1"],
    }

    thing["connector_drawing"] = "usb_a"
    thing["diagram_contact_count"] = contact_count
    thing["diagram_outline_width"] = width
    thing["diagram_outline_height"] = shell_height
    return width, shell_height


def _get_usb_c_pcb_pad_details():
    """Return the TYPE-C-31-M-12 recommended PCB pads from left to right."""
    # The datasheet uses four 0.60 mm power pads and eight 0.30 mm signal
    # pads.  Keeping every pad explicit makes footprint corrections easy.
    return [
        {
            "number": "GND@1",
            "label": "gnd",
            "x_mm": -3.25,
            "width_mm": 0.60,
            "source_pins": ["A1", "B12"],
        },
        {
            "number": "VBUS@1",
            "label": "vbus",
            "x_mm": -2.45,
            "width_mm": 0.60,
            "source_pins": ["A4", "B9"],
        },
        {
            "number": "SBU2",
            "label": "sbu2",
            "x_mm": -1.75,
            "width_mm": 0.30,
            "source_pins": ["B8"],
        },
        {
            "number": "CC1",
            "label": "cc1",
            "x_mm": -1.25,
            "width_mm": 0.30,
            "source_pins": ["A5"],
        },
        {
            "number": "DN2",
            "label": "dn2",
            "x_mm": -0.75,
            "width_mm": 0.30,
            "source_pins": ["B7"],
        },
        {
            "number": "DP1",
            "label": "dp1",
            "x_mm": -0.25,
            "width_mm": 0.30,
            "source_pins": ["A6"],
        },
        {
            "number": "DN1",
            "label": "dn1",
            "x_mm": 0.25,
            "width_mm": 0.30,
            "source_pins": ["A7"],
        },
        {
            "number": "DP2",
            "label": "dp2",
            "x_mm": 0.75,
            "width_mm": 0.30,
            "source_pins": ["B6"],
        },
        {
            "number": "SBU1",
            "label": "sbu1",
            "x_mm": 1.25,
            "width_mm": 0.30,
            "source_pins": ["A8"],
        },
        {
            "number": "CC2",
            "label": "cc2",
            "x_mm": 1.75,
            "width_mm": 0.30,
            "source_pins": ["B5"],
        },
        {
            "number": "VBUS@2",
            "label": "vbus",
            "x_mm": 2.45,
            "width_mm": 0.60,
            "source_pins": ["A9", "B4"],
        },
        {
            "number": "GND@2",
            "label": "gnd",
            "x_mm": 3.25,
            "width_mm": 0.60,
            "source_pins": ["A12", "B1"],
        },
    ]


def _add_usb_c_connector_outline(thing, width=30, height=16, pos=None):
    """Draw the TYPE-C-31-M-12 shell, rear contacts, tabs, and port."""
    if pos is None:
        pos = [0, 0, 0]

    dimensions = thing.get("connector_dimensions_mm", {})
    shell_width = width
    shell_height = height

    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[shell_width, shell_height, 0],
        r=min(shell_width * 0.07, shell_height * 0.10),
        pos=copy.deepcopy(pos),
    )

    shell_width_mm = float(dimensions.get("shell_width", 8.94))
    body_depth_mm = float(dimensions.get("body_depth", 7.35))
    pad_length_mm = float(dimensions.get("pcb_pad_length", 1.5))
    pad_length = shell_height * pad_length_mm / body_depth_mm
    thing["diagram_pin_positions"] = []
    pcb_pad_details = _get_usb_c_pcb_pad_details()
    for pad_detail in pcb_pad_details:
        contact_pos = copy.deepcopy(pos)
        contact_pos[0] += shell_width * pad_detail["x_mm"] / shell_width_mm
        contact_pos[1] += shell_height * 0.44
        contact_width = shell_width * pad_detail["width_mm"] / shell_width_mm
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[contact_width, pad_length, 0],
            pos=contact_pos,
        )
        thing["diagram_pin_positions"].append(
            {
                "number": pad_detail["number"],
                "label": pad_detail["label"],
                "source_pins": copy.deepcopy(pad_detail["source_pins"]),
                "side": "contact",
                "pos": copy.deepcopy(contact_pos),
                "size": [contact_width, pad_length, 0],
            }
        )

    # Four shell tabs follow the recommended PCB layout: two toward the rear
    # and two toward the front, mirrored about the connector centreline.
    mount_y_positions = [shell_height * 0.28, -shell_height * 0.28]
    for side in [-1, 1]:
        for mount_y in mount_y_positions:
            mount_pos = copy.deepcopy(pos)
            mount_pos[0] += side * shell_width * 0.43
            mount_pos[1] += mount_y
            opsvg.se(
                thing,
                shape="rounded_rectangle",
                style="component.pad",
                css_class="pad",
                size=[shell_width * 0.09, shell_height * 0.18, 0],
                r=min(shell_width, shell_height) * 0.025,
                pos=mount_pos,
            )

    # Two latch windows and the central shell seam match the top view.
    window_x_positions = [-shell_width * 0.25, shell_width * 0.25]
    for window_x in window_x_positions:
        window_pos = copy.deepcopy(pos)
        window_pos[0] += window_x
        window_pos[1] += shell_height * 0.13
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.hole",
            size=[shell_width * 0.17, shell_height * 0.12, 0],
            r=min(shell_width, shell_height) * 0.025,
            pos=window_pos,
        )
    opsvg.se(
        thing,
        shape="line",
        style="component.pin",
        p1=[0, -shell_height * 0.08],
        p2=[0, shell_height * 0.30],
        pos=copy.deepcopy(pos),
    )

    opening_pos = copy.deepcopy(pos)
    opening_pos[1] -= shell_height * 0.27
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.hole",
        size=[shell_width * 0.80, shell_height * 0.22, 0],
        r=shell_height * 0.09,
        pos=opening_pos,
    )
    tongue_pos = copy.deepcopy(opening_pos)
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[shell_width * 0.55, shell_height * 0.065, 0],
        r=shell_height * 0.02,
        pos=tongue_pos,
    )

    pin_one_pos = copy.deepcopy(thing["diagram_pin_positions"][0]["pos"])
    opsvg.se(
        thing,
        shape="circle",
        style="component.pin_one",
        r=min(width, height) * 0.035,
        pos=pin_one_pos,
    )
    thing["diagram_orientation_anchor"] = {
        "pos": copy.deepcopy(pin_one_pos),
        "identifiers": ["GND@1", "A1", "GND"],
    }

    thing["connector_drawing"] = "usb_c"
    thing["diagram_contact_count"] = len(pcb_pad_details)
    thing["diagram_outline_width"] = shell_width
    thing["diagram_outline_height"] = shell_height
    return shell_width, shell_height


def _get_connector_view_size(thing, view_name):
    """Return a readable connector view size while preserving its ratio."""
    if thing.get("pcb_mountable") is False and thing.get("package_drawing"):
        drawing = thing["package_drawing"]
        if view_name == "side":
            drawing = drawing.get("side", drawing)
        width, height = drawing["overall"]
        scale = min(30.0 / width, 24.0 / height)
        return [width * scale, height * scale]
    connector_type = str(package_token(thing))
    dimensions = thing.get("connector_dimensions_mm", {})

    if connector_type == "header":
        orientation = str(thing.get("taxonomy_5", ""))
        if view_name == "side" and "right_angle" in orientation:
            return [32.0, 20.0]
        if view_name in ["top", "bottom"]:
            # Keep each 2.50 mm collar visible at both ends of the 1--40
            # position family. A fixed 32 mm row made one pin enormous and
            # compressed forty pins into a solid bar.
            pin_count = max(1, _get_number_from_taxonomy(thing, ["taxonomy_6"]))
            header = _header_dimensions(thing)
            row_extent = max(8.0, pin_count * 3.0)
            collar_extent = (
                row_extent * header["plastic_width"] / (pin_count * header["pin_pitch"])
            )
            return [row_extent, collar_extent]
        return [24.0, 32.0]

    physical_width = float(thing.get("dimensions_mm", {}).get("length", 10.0))
    physical_depth = float(thing.get("dimensions_mm", {}).get("width", 5.0))
    if view_name == "side":
        physical_width = float(dimensions.get("side_depth", physical_depth))
        physical_depth = float(dimensions.get("overall_height", physical_depth / 2))

    drawing_width = 30.0
    drawing_height = drawing_width * physical_depth / max(physical_width, 0.1)
    if drawing_height > 24.0:
        scale = 24.0 / drawing_height
        drawing_width *= scale
        drawing_height *= scale
    return [drawing_width, drawing_height]


def _add_usb_c_bottom_view(thing, width, height, pos=None):
    """Draw the TYPE-C-31-M-12 PCB-facing shell and exposed pads."""
    if pos is None:
        pos = [0, 0, 0]
    dimensions = thing.get("connector_dimensions_mm", {})
    shell_width_mm = float(dimensions.get("shell_width", 8.94))
    body_depth_mm = float(dimensions.get("body_depth", 7.35))
    bottom_depth_mm = float(dimensions.get("bottom_body_depth", 6.28))
    pad_length_mm = float(dimensions.get("pcb_pad_length", 1.5))
    body_height = height * bottom_depth_mm / body_depth_mm
    body_pos = copy.deepcopy(pos)
    body_pos[1] -= (height - body_height) / 2

    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[width, body_height, 0],
        r=min(width, body_height) * 0.06,
        pos=body_pos,
    )

    pad_length = height * pad_length_mm / body_depth_mm
    pad_y = pos[1] + height / 2 - pad_length / 2
    for pad_detail in _get_usb_c_pcb_pad_details():
        pad_width = width * pad_detail["width_mm"] / shell_width_mm
        pad_pos = [pos[0] + width * pad_detail["x_mm"] / shell_width_mm, pad_y, 0]
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[pad_width, pad_length, 0],
            pos=pad_pos,
        )

    mount_details = [
        [-0.43, 0.27, 0.09, 0.18],
        [0.43, 0.27, 0.09, 0.18],
        [-0.43, -0.27, 0.09, 0.18],
        [0.43, -0.27, 0.09, 0.18],
    ]
    for mount_detail in mount_details:
        mount_pos = [
            pos[0] + width * mount_detail[0],
            pos[1] + height * mount_detail[1],
            0,
        ]
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.pad",
            css_class="pad",
            size=[width * mount_detail[2], height * mount_detail[3], 0],
            r=min(width, height) * 0.02,
            pos=mount_pos,
        )

    locating_pin_x_positions = [-0.28, 0.28]
    for locating_pin_x in locating_pin_x_positions:
        locating_pin_pos = [pos[0] + width * locating_pin_x, pos[1] - height * 0.22, 0]
        opsvg.se(
            thing,
            shape="circle",
            style="component.hole",
            r=min(width, height) * 0.025,
            pos=locating_pin_pos,
        )


def _add_usb_a_bottom_view(thing, width, height, pos=None):
    """Draw the 912-121A2023S10100 PCB-facing shell and SMT contacts."""
    if pos is None:
        pos = [0, 0, 0]
    dimensions = thing.get("connector_dimensions_mm", {})
    shell_width_mm = float(dimensions.get("shell_width", 13.1))
    body_depth_mm = float(dimensions.get("body_depth", 10.6))

    opsvg.se(
        thing,
        shape="rect",
        style="component.body",
        size=[width * shell_width_mm / 14.3, height, 0],
        pos=copy.deepcopy(pos),
    )

    contact_count = int(dimensions.get("contact_count", 4))
    contact_pitch = width * float(dimensions.get("contact_pitch", 2.0)) / 14.3
    contact_width = width * float(dimensions.get("contact_width", 1.0)) / 14.3
    contact_length = height * 0.17
    for contact_index in range(contact_count):
        contact_x = (contact_index - (contact_count - 1) / 2) * contact_pitch
        contact_pos = [pos[0] + contact_x, pos[1] + height * 0.43, 0]
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[contact_width, contact_length, 0],
            pos=contact_pos,
        )

    shell_mount_x_positions = [-1, 1]
    for shell_mount_x in shell_mount_x_positions:
        mount_pos = [pos[0] + shell_mount_x * width * 0.46, pos[1], 0]
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[width * 0.08, height * 0.34, 0],
            pos=mount_pos,
        )


def _add_header_bottom_view(thing, width, height, pos=None):
    """Draw the PCB-facing side of a single-row vertical header."""
    if pos is None:
        pos = [0, 0, 0]
    _add_connector_outline(thing, width=width, height=height, pos=pos)


def _add_connector_side_view(thing, width, height, pos=None):
    """Draw an undimensioned side elevation from connector datasheet values."""
    if pos is None:
        pos = [0, 0, 0]
    connector_type = str(package_token(thing))
    dimensions = thing.get("connector_dimensions_mm", {})

    if (
        connector_type == "easyc"
        and str(thing.get("taxonomy_4", "")) == "1_25_mm_pitch"
    ):
        body_width = width * 0.62
        body_height = height * 0.64
        body_pos = [pos[0] - width * 0.08, pos[1] - height * 0.12, 0]
        opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.body",
            size=[body_width, body_height, 0],
            r=min(body_width, body_height) * 0.08,
            pos=body_pos,
        )
        tail_width = max(0.7, width * 0.035)
        tail_length = height * 0.42
        for index in range(4):
            pin_x = pos[0] - width * 0.22 + index * width * 0.147
            opsvg.se(
                thing,
                shape="rect",
                style="component.pad",
                css_class="pad",
                size=[tail_width, tail_length, 0],
                pos=[pin_x, pos[1] + height * 0.25, 0],
            )
        return body_width, body_height + tail_length

    if connector_type == "header":
        header_dimensions = thing.get("header_dimensions_mm", {})
        pin_total = float(header_dimensions.get("pin_length_total", 10.92))
        plastic_height = float(header_dimensions.get("plastic_height", 2.54))
        tail_length = float(header_dimensions.get("pin_length_tail", 2.54))
        pin_width = max(0.8, width * 0.05)
        orientation = str(thing.get("taxonomy_5", ""))
        if "right_angle" in orientation:
            # KiCad PinHeader_1xNN_P2.54mm_Horizontal is a bent square pin:
            # the carrier is a short block, the mating leg leaves sideways,
            # and the board leg turns down. The short/long variants differ in
            # the length of that downward leg.
            board_leg_mm = tail_length
            if "long_pin" in orientation:
                board_leg_mm = float(header_dimensions.get("pin_length_post", 5.84))
            board_leg_px = height * board_leg_mm / max(pin_total, 0.1)
            plastic_height_px = height * plastic_height / max(pin_total, 0.1)
            body_width_px = width * 0.22
            body_center_y = pos[1] + height * 0.17
            body_right = pos[0] + body_width_px / 2
            bend_x = pos[0] + width * 0.38
            pin_y = body_center_y - plastic_height_px * 0.18
            opsvg.se(
                thing,
                shape="rect",
                style="component.pad",
                css_class="pad",
                size=[bend_x - body_right, pin_width, 0],
                pos=[(body_right + bend_x) / 2, pin_y, 0],
            )
            opsvg.se(
                thing,
                shape="rect",
                style="component.pad",
                css_class="pad",
                size=[pin_width, board_leg_px, 0],
                pos=[bend_x, pin_y - board_leg_px / 2, 0],
            )
            opsvg.se(
                thing,
                shape="rect",
                style="component.body_dark",
                size=[body_width_px, plastic_height_px, 0],
                pos=[pos[0], body_center_y, 0],
            )
            return
        plastic_drawing_height = height * plastic_height / pin_total
        plastic_bottom = pos[1] - height / 2 + height * tail_length / pin_total
        plastic_center = plastic_bottom + plastic_drawing_height / 2
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[pin_width, height, 0],
            pos=copy.deepcopy(pos),
        )
        opsvg.se(
            thing,
            shape="rect",
            style="component.body_dark",
            size=[width * 0.55, plastic_drawing_height, 0],
            pos=[pos[0], plastic_center, 0],
        )
        return

    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[width, height, 0],
        r=min(width, height) * 0.06,
        pos=copy.deepcopy(pos),
    )

    port_height_mm = float(
        dimensions.get("port_height", dimensions.get("receptacle_height", 2.56))
    )
    overall_height_mm = float(dimensions.get("overall_height", port_height_mm))
    port_height = height * port_height_mm / max(overall_height_mm, 0.1)
    port_pos = [pos[0] - width * 0.42, pos[1], 0]
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.hole",
        size=[width * 0.16, port_height * 0.72, 0],
        r=min(width, height) * 0.04,
        pos=port_pos,
    )

    rear_contact_pos = [pos[0] + width * 0.47, pos[1] - height * 0.22, 0]
    opsvg.se(
        thing,
        shape="rect",
        style="component.pad",
        css_class="pad",
        size=[width * 0.12, height * 0.16, 0],
        pos=rear_contact_pos,
    )
    mount_x_positions = [-0.20, 0.28]
    for mount_x in mount_x_positions:
        mount_pos = [pos[0] + width * mount_x, pos[1] - height * 0.48, 0]
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[width * 0.07, height * 0.22, 0],
            pos=mount_pos,
        )
