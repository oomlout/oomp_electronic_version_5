from helper.dimension.preview import preview_example
from helper.dimension.primitives import (
    _add_diagram_bounds,
    _get_number_from_taxonomy,
)
from helper.dimension.annotations import (
    _add_dimension_line,
    _add_horizontal_dimension,
    _add_vertical_dimension,
    _get_dimension_label,
)
from helper.dimension.texts import (
    _add_text,
)
from helper.dimension.drawing import (
    copy,
    opsvg,
)


def action(thing, width=22, height=10, pos=None):
    """Append the outline to the shared drawing and return its extents."""
    thing.setdefault("svg_components", [])
    return _add_254_header_physical_outline(thing, width, height, pos)


def _add_254_header_physical_outline(thing, width=30, height=16, pos=None):
    """Physical top view from the LCSC 2.54 mm single-row header drawings.

    Each pin sits in a 2.50 mm square collar on the 2.54 mm pitch.  Scaling
    both directions from the pitch preserves the very narrow real profile of
    longer headers rather than stretching the collar to fill the diagram.
    Right-angle variants show their 3 mm or 6 mm board-facing leg alongside
    that carrier, as in the mechanical front elevation.
    """
    if pos is None:
        pos = [0, 0, 0]
    pin_count = max(1, _get_number_from_taxonomy(thing, ["taxonomy_6"]))
    dimensions = _header_dimensions(thing)
    is_right_angle = "right_angle" in str(thing.get("taxonomy_5", ""))
    pitch = width / pin_count
    scale = pitch / dimensions["pin_pitch"]
    cell_width = max(0.45, dimensions["plastic_width"] * scale)
    cell_height = max(0.45, dimensions["plastic_height"] * scale)
    body_center_x = pos[0]
    body_left = body_center_x - cell_width / 2
    lead_width = max(0.22, dimensions["pin_square"] * scale)
    lead_extension = dimensions["pin_length_tail"] * scale if is_right_angle else 0.0
    cell_stroke_width = max(0.12, min(0.65, cell_width * 0.20))
    lead_stroke_width = max(0.10, min(0.45, lead_width * 0.50))

    thing["diagram_pin_positions"] = []
    for pin_index in range(pin_count):
        pin_y = pos[1] + width / 2 - pitch * (pin_index + 0.5)
        cell_top = pin_y + cell_height / 2
        cell_bottom = pin_y - cell_height / 2
        cell_left = body_left
        cell_right = body_left + cell_width
        # The sheet has only a small corner break, not a capsule/hexagon.
        chamfer = min(cell_width * 0.10, cell_height * 0.10)
        if is_right_angle:
            # The drawing's board-side leg emerges from the carrier edge.
            opsvg.se(
                thing,
                shape="rect",
                style="component.pad",
                css_class="pad",
                size=[lead_extension, lead_width, 0],
                stroke_width=lead_stroke_width,
                pos=[cell_left - lead_extension / 2, pin_y, 0],
            )
        opsvg.se(
            thing,
            shape="polygon",
            style="component.body",
            stroke_width=cell_stroke_width,
            points=[
                [cell_left + chamfer, cell_top],
                [cell_right - chamfer, cell_top],
                [cell_right, cell_top - chamfer],
                [cell_right, cell_bottom + chamfer],
                [cell_right - chamfer, cell_bottom],
                [cell_left + chamfer, cell_bottom],
                [cell_left, cell_bottom + chamfer],
                [cell_left, cell_top - chamfer],
            ],
            pos=[0, 0, 0],
        )
        socket_size = min(cell_width * 0.40, cell_height * 0.40)
        pin_size = max(0.18, dimensions["pin_square"] * scale)
        socket_stroke_width = max(0.06, min(0.25, socket_size * 0.25))
        pin_stroke_width = max(0.08, min(0.40, pin_size * 0.45))
        pin_pos = [body_center_x, pin_y, 0]
        opsvg.se(
            thing,
            shape="rect",
            style="component.hole",
            size=[socket_size, socket_size, 0],
            stroke_width=socket_stroke_width,
            pos=copy.deepcopy(pin_pos),
        )
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[pin_size, pin_size, 0],
            stroke_width=pin_stroke_width,
            pos=copy.deepcopy(pin_pos),
        )
        thing["diagram_pin_positions"].append(
            {
                "number": str(pin_index + 1),
                "side": "header",
                "pos": copy.deepcopy(pin_pos),
                "size": [pin_size, pin_size, 0],
            }
        )
    first_pin = thing["diagram_pin_positions"][0]
    thing["diagram_orientation_anchor"] = {
        "pos": copy.deepcopy(first_pin["pos"]),
        "identifiers": ["1"],
    }
    thing["diagram_outline_width"] = cell_width + lead_extension
    thing["diagram_outline_height"] = width
    return thing["diagram_outline_width"], width


def _header_dimensions(thing):
    """Physical values shared by the LCSC 2.54 mm header series."""
    dimensions = dict(thing.get("header_dimensions_mm", {}))
    return {
        "pin_pitch": float(dimensions.get("pin_pitch", 2.54)),
        "pin_square": float(dimensions.get("pin_square", 0.64)),
        "plastic_height": float(dimensions.get("plastic_height", 2.5)),
        "plastic_width": float(dimensions.get("plastic_width", 2.5)),
        "pin_length_post": float(dimensions.get("pin_length_post", 6.0)),
        "pin_length_tail": float(dimensions.get("pin_length_tail", 3.0)),
        "pin_length_total": float(dimensions.get("pin_length_total", 11.6)),
        "pcb_hole_diameter": float(dimensions.get("pcb_hole_diameter", 1.02)),
    }


def _header_row_extent_for_slot(thing, maximum_extent, minimum_extent=8.0):
    """Readable row length for a bounded diagram without distorting 1 pin."""
    pin_count = max(1, _get_number_from_taxonomy(thing, ["taxonomy_6"]))
    return min(float(maximum_extent), max(float(minimum_extent), pin_count * 3.0))


def _header_front_center_x(thing, row_extent):
    """X offset that centres the collar plus any right-angle tail."""
    if "right_angle" not in str(thing.get("taxonomy_5", "")):
        return 0.0
    pin_count = max(1, _get_number_from_taxonomy(thing, ["taxonomy_6"]))
    dimensions = _header_dimensions(thing)
    scale = float(row_extent) / (pin_count * dimensions["pin_pitch"])
    return dimensions["pin_length_tail"] * scale / 2


def _add_254_header_bottom_view(thing, width=30, height=16, pos=None):
    """LCSC recommended PCB layout: one row of round 1.02 mm drills."""
    if pos is None:
        pos = [0, 0, 0]
    pin_count = max(1, _get_number_from_taxonomy(thing, ["taxonomy_6"]))
    dimensions = _header_dimensions(thing)
    pitch = width / pin_count
    drill_diameter = max(
        0.55,
        min(2.15, pitch * dimensions["pcb_hole_diameter"] / dimensions["pin_pitch"]),
    )
    thing["diagram_pin_positions"] = []
    for pin_index in range(pin_count):
        pin_pos = [pos[0], pos[1] + width / 2 - pitch * (pin_index + 0.5), 0]
        opsvg.se(
            thing,
            shape="circle",
            style="component.hole",
            r=drill_diameter / 2,
            pos=copy.deepcopy(pin_pos),
        )
        thing["diagram_pin_positions"].append(
            {
                "number": str(pin_index + 1),
                "side": "pcb",
                "pos": copy.deepcopy(pin_pos),
                "size": [drill_diameter, drill_diameter, 0],
            }
        )
    thing["diagram_orientation_anchor"] = {
        "pos": copy.deepcopy(thing["diagram_pin_positions"][0]["pos"]),
        "identifiers": ["1"],
    }
    thing["diagram_outline_width"] = drill_diameter
    thing["diagram_outline_height"] = width
    return drill_diameter, width


def _add_254_header_side_view(thing, width=24, height=32, pos=None):
    """End elevation using the PA/PC legs and 2.50 mm carrier in the sheets."""
    if pos is None:
        pos = [0, 0, 0]
    dimensions = _header_dimensions(thing)
    orientation = str(thing.get("taxonomy_5", ""))
    if "right_angle" in orientation:
        mating_length = dimensions["pin_length_post"]
        board_length = dimensions["pin_length_tail"]
        profile_width_mm = mating_length + dimensions["plastic_width"] + 1.2
        profile_height_mm = board_length + dimensions["plastic_height"]
        scale = min(width * 0.82 / profile_width_mm, height * 0.76 / profile_height_mm)
        body_width = dimensions["plastic_width"] * scale
        body_height = dimensions["plastic_height"] * scale
        pin_width = max(0.22, dimensions["pin_square"] * scale)
        # Centre the complete bent-pin silhouette, not just the plastic.  The
        # short profile has a 6 mm mating post, so centring the carrier left
        # its exposed end just outside the side-view canvas.
        body_center = [
            pos[0] + (mating_length - 0.72) * scale / 2,
            pos[1] + (board_length - dimensions["plastic_height"] / 2) * scale / 2,
            0,
        ]
        body_left = body_center[0] - body_width / 2
        body_right = body_center[0] + body_width / 2
        lead_y = body_center[1]
        bend_x = body_right + 0.72 * scale
        # Draw exposed metal first, then overlay the insulating carrier. This
        # reproduces the sheet's continuous 90-degree square pin without a
        # distracting line through the black plastic.
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[mating_length * scale, pin_width, 0],
            pos=[body_left - mating_length * scale / 2, lead_y, 0],
        )
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[bend_x - body_right, pin_width, 0],
            pos=[(body_right + bend_x) / 2, lead_y, 0],
        )
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[pin_width, board_length * scale, 0],
            pos=[bend_x, lead_y - board_length * scale / 2, 0],
        )
        opsvg.se(
            thing,
            shape="rect",
            style="component.body_dark",
            size=[body_width, body_height, 0],
            pos=copy.deepcopy(body_center),
        )
        thing["header_side_geometry"] = {
            "right_angle": True,
            "scale": scale,
            "body_left": body_left,
            "body_right": body_right,
            "body_bottom": body_center[1] - body_height / 2,
            "body_top": body_center[1] + body_height / 2,
            "lead_y": lead_y,
            "mating_start_x": body_left - mating_length * scale,
            "bend_x": bend_x,
            "board_end_y": lead_y - board_length * scale,
            "mating_length": mating_length,
            "board_length": board_length,
        }
        return profile_width_mm * scale, profile_height_mm * scale

    total_length = max(0.1, dimensions["pin_length_total"])
    scale = height * 0.80 / total_length
    body_height = dimensions["plastic_height"] * scale
    body_width = dimensions["plastic_width"] * scale
    pin_width = max(0.22, dimensions["pin_square"] * scale)
    body_center_y = (
        pos[1]
        + (dimensions["pin_length_tail"] - dimensions["pin_length_post"]) * scale / 2
    )
    opsvg.se(
        thing,
        shape="rect",
        style="component.pad",
        css_class="pad",
        size=[pin_width, total_length * scale, 0],
        pos=[pos[0], pos[1], 0],
    )
    opsvg.se(
        thing,
        shape="rect",
        style="component.body_dark",
        size=[body_width, body_height, 0],
        pos=[pos[0], body_center_y, 0],
    )
    thing["header_side_geometry"] = {
        "right_angle": False,
        "scale": scale,
        "body_left": pos[0] - body_width / 2,
        "body_right": pos[0] + body_width / 2,
        "body_bottom": body_center_y - body_height / 2,
        "body_top": body_center_y + body_height / 2,
        "pin_bottom": pos[1] - total_length * scale / 2,
        "pin_top": pos[1] + total_length * scale / 2,
    }
    return body_width, total_length * scale


def _add_header_dimensions(thing, show_titles=False):
    """Datasheet-style top/front and side dimensions for 2.54 mm headers."""
    dimensions = _header_dimensions(thing)
    pin_count = max(1, _get_number_from_taxonomy(thing, ["taxonomy_6"]))
    orientation = str(thing.get("taxonomy_5", ""))
    is_right_angle = "right_angle" in orientation
    plastic_length = float(
        thing.get("header_dimensions_mm", {}).get(
            "plastic_length", pin_count * dimensions["pin_pitch"]
        )
    )
    pin_pitch = dimensions["pin_pitch"]
    pin_square = dimensions["pin_square"]
    pin_thickness = float(
        thing.get("header_dimensions_mm", {}).get("pin_thickness", pin_square)
    )

    opsvg.se(thing, shape="rect", style="background", size=[82, 72, 0], pos=[0, 0, 0])

    # Front/top view.  The row is bounded for the dimension sheet, while each
    # collar retains the same scale in both axes and short/long bent tails are
    # taken from the same shared physical drawer used by normal diagrams.
    top_view_pos = [-15, 2, 0]
    top_row_extent = _header_row_extent_for_slot(thing, 36.0)
    top_scale = top_row_extent / (pin_count * pin_pitch)
    collar_width = dimensions["plastic_width"] * top_scale
    _add_254_header_physical_outline(
        thing,
        width=top_row_extent,
        height=collar_width,
        pos=top_view_pos,
    )
    top_view_left = top_view_pos[0] - collar_width / 2
    top_view_right = top_view_pos[0] + collar_width / 2
    top_view_bottom = top_view_pos[1] - top_row_extent / 2
    top_view_top = top_view_pos[1] + top_row_extent / 2

    _add_dimension_line(thing, [top_view_left, top_view_bottom], [-24, top_view_bottom])
    _add_dimension_line(thing, [top_view_left, top_view_top], [-24, top_view_top])
    _add_vertical_dimension(
        thing,
        -24,
        top_view_bottom,
        top_view_top,
        _get_dimension_label("plastic length", plastic_length, show_titles),
        text_x=-28,
    )
    _add_dimension_line(thing, [top_view_left, top_view_bottom], [top_view_left, -21])
    _add_dimension_line(thing, [top_view_right, top_view_bottom], [top_view_right, -21])
    _add_horizontal_dimension(
        thing,
        top_view_left,
        top_view_right,
        -21,
        _get_dimension_label("plastic width", dimensions["plastic_width"], show_titles),
        text_y=-25,
    )

    pin_positions = thing.get("diagram_pin_positions", [])
    if len(pin_positions) >= 2:
        first_pin_y = pin_positions[0]["pos"][1]
        second_pin_y = pin_positions[1]["pos"][1]
        pitch_x = top_view_right + 5
        _add_dimension_line(
            thing, [top_view_right, first_pin_y], [pitch_x, first_pin_y]
        )
        _add_dimension_line(
            thing, [top_view_right, second_pin_y], [pitch_x, second_pin_y]
        )
        _add_vertical_dimension(
            thing,
            pitch_x,
            second_pin_y,
            first_pin_y,
            _get_dimension_label("pitch", pin_pitch, show_titles),
            text_x=pitch_x + 3,
        )

    # Enlarged 0.64 mm square pin detail, matching the sheet callout.
    pin_detail_pos = [27, 22, 0]
    pin_detail_height = 5 * pin_thickness / pin_square
    opsvg.se(
        thing,
        shape="rect",
        style="component.pad",
        css_class="pad",
        size=[5, pin_detail_height, 0],
        pos=pin_detail_pos,
    )
    pin_dimension_title = "pin square" if pin_thickness == pin_square else "pin"
    pin_dimension_value = (
        pin_square
        if pin_thickness == pin_square
        else f"{pin_square:g} x {pin_thickness:g}"
    )
    _add_horizontal_dimension(
        thing,
        pin_detail_pos[0] - 2.5,
        pin_detail_pos[0] + 2.5,
        17.5,
        _get_dimension_label(pin_dimension_title, pin_dimension_value, show_titles),
        text_y=14,
    )

    # Side view.  Straight and right-angle parts deliberately use different
    # dimension schemes: a bent pin must never inherit the old vertical-pin
    # total/post/tail graphic.
    side_pos = [20, -7, 0]
    _add_254_header_side_view(thing, width=28, height=32, pos=side_pos)
    geometry = thing.get("header_side_geometry", {})
    if is_right_angle and geometry.get("right_angle"):
        mating_start = geometry["mating_start_x"]
        body_left = geometry["body_left"]
        horizontal_y = geometry["body_top"] + 5
        _add_dimension_line(
            thing, [mating_start, geometry["lead_y"]], [mating_start, horizontal_y]
        )
        _add_dimension_line(
            thing, [body_left, geometry["lead_y"]], [body_left, horizontal_y]
        )
        _add_horizontal_dimension(
            thing,
            mating_start,
            body_left,
            horizontal_y,
            _get_dimension_label("post", geometry["mating_length"], show_titles),
            text_y=horizontal_y + 3,
        )
        tail_x = geometry["bend_x"] + 5
        _add_dimension_line(
            thing,
            [geometry["bend_x"], geometry["lead_y"]],
            [tail_x, geometry["lead_y"]],
        )
        _add_dimension_line(
            thing,
            [geometry["bend_x"], geometry["board_end_y"]],
            [tail_x, geometry["board_end_y"]],
        )
        _add_vertical_dimension(
            thing,
            tail_x,
            geometry["board_end_y"],
            geometry["lead_y"],
            _get_dimension_label("tail", geometry["board_length"], show_titles),
            text_x=tail_x + 3,
        )
        _add_text(
            thing,
            _get_dimension_label("plastic", dimensions["plastic_height"], show_titles),
            "label.dimension",
            [side_pos[0], -30, 0],
            size=2.3,
        )
    else:
        pin_bottom = geometry["pin_bottom"]
        pin_top = geometry["pin_top"]
        body_bottom = geometry["body_bottom"]
        body_top = geometry["body_top"]
        _add_vertical_dimension(
            thing,
            31,
            pin_bottom,
            pin_top,
            _get_dimension_label(
                "pin total", dimensions["pin_length_total"], show_titles
            ),
            text_x=35,
        )
        _add_vertical_dimension(
            thing,
            11,
            body_top,
            pin_top,
            _get_dimension_label("post", dimensions["pin_length_post"], show_titles),
            text_x=8,
        )
        _add_vertical_dimension(
            thing,
            11,
            pin_bottom,
            body_bottom,
            _get_dimension_label("tail", dimensions["pin_length_tail"], show_titles),
            text_x=8,
        )
        _add_text(
            thing,
            _get_dimension_label(
                "plastic height", dimensions["plastic_height"], show_titles
            ),
            "label.dimension",
            [side_pos[0], -30, 0],
            size=2.3,
        )


def _add_254_header_identity_base(thing, line_count=1):
    """Header plus a clear label area for ID/hash/word diagrams."""
    row_extent = _header_row_extent_for_slot(thing, 24.0)
    pin_count = max(1, _get_number_from_taxonomy(thing, ["taxonomy_6"]))
    dimensions = _header_dimensions(thing)
    scale = row_extent / (pin_count * dimensions["pin_pitch"])
    cross_extent = dimensions["plastic_width"] * scale
    if "right_angle" in str(thing.get("taxonomy_5", "")):
        cross_extent += dimensions["pin_length_tail"] * scale
    label_depth = 7.0 + max(0, line_count - 1) * 3.4
    canvas_width = max(38.0, cross_extent + 8.0)
    canvas_height = max(28.0, row_extent + label_depth + 6.0)
    body_y = label_depth / 2
    body_x = _header_front_center_x(thing, row_extent)
    _add_diagram_bounds(thing, canvas_width, canvas_height)
    _add_254_header_physical_outline(
        thing, width=row_extent, height=cross_extent, pos=[body_x, body_y, 0]
    )
    return body_y - row_extent / 2 - 3.6
