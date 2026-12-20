"""Shared SVG annotations for electronic component drawings."""

from helper.dimension import drawing as svg
from helper.dimension import texts


def _format_dimension_mm(value):
    if isinstance(value, (int, float)):
        return f"{value:g} mm"
    return f"{value} mm"


def _format_dimension_range_mm(minimum, maximum, nominal):
    if minimum is not None and maximum is not None:
        if minimum == maximum:
            return _format_dimension_mm(minimum)
        return f"{minimum:g}-{maximum:g} mm"
    return _format_dimension_mm(nominal)


def _add_dimension_line(thing, p1, p2):

    svg.opsvg.se(
        thing,
        shape="line",
        style="dimension.line",
        p1=svg.copy.deepcopy(p1),
        p2=svg.copy.deepcopy(p2),
        pos=[0, 0, 0],
    )


def _add_horizontal_dimension(thing, x1, x2, y, text, text_y=None):

    if text_y is None:
        text_y = y - 3.5
    dimension_lines = [
        [[x1, y], [x2, y]],
        [[x1 - 0.8, y - 0.8], [x1 + 0.8, y + 0.8]],
        [[x2 - 0.8, y - 0.8], [x2 + 0.8, y + 0.8]],
    ]
    for dimension_line in dimension_lines:
        _add_dimension_line(thing, dimension_line[0], dimension_line[1])
    texts._add_text(
        thing, text, "label.dimension", [(x1 + x2) / 2, text_y, 0], size=2.5
    )


def _add_vertical_dimension(thing, x, y1, y2, text, text_x=None):

    if text_x is None:
        text_x = x - 3.5
    dimension_lines = [
        [[x, y1], [x, y2]],
        [[x - 0.8, y1 - 0.8], [x + 0.8, y1 + 0.8]],
        [[x - 0.8, y2 - 0.8], [x + 0.8, y2 + 0.8]],
    ]
    for dimension_line in dimension_lines:
        _add_dimension_line(thing, dimension_line[0], dimension_line[1])
    texts._add_text(
        thing,
        text,
        "label.dimension",
        [text_x, (y1 + y2) / 2, 0],
        size=2.5,
        rot=[0, 0, 90],
    )


def _get_dimension_label(title, value, show_titles):
    value_text = _format_dimension_mm(value)
    if show_titles:
        return f"{title} {value_text}"
    return value_text


def _add_component_dimensions(thing, body_width, body_height, show_titles=False):
    """Draw editable horizontal and vertical dimensions around a component."""

    body_left = -body_width / 2
    body_right = body_width / 2
    body_top = body_height / 2
    body_bottom = -body_height / 2

    horizontal_dimension_y = -body_height / 2 - 6
    vertical_dimension_x = body_width / 2 + 6

    # Extension lines, dimension lines, and diagonal end ticks.
    dimension_lines = [
        [[body_left, body_bottom], [body_left, horizontal_dimension_y - 1]],
        [[body_right, body_bottom], [body_right, horizontal_dimension_y - 1]],
        [[body_left, horizontal_dimension_y], [body_right, horizontal_dimension_y]],
        [
            [body_left - 1, horizontal_dimension_y - 1],
            [body_left + 1, horizontal_dimension_y + 1],
        ],
        [
            [body_right - 1, horizontal_dimension_y - 1],
            [body_right + 1, horizontal_dimension_y + 1],
        ],
        [[body_right, body_bottom], [vertical_dimension_x + 1, body_bottom]],
        [[body_right, body_top], [vertical_dimension_x + 1, body_top]],
        [[vertical_dimension_x, body_bottom], [vertical_dimension_x, body_top]],
        [
            [vertical_dimension_x - 1, body_bottom - 1],
            [vertical_dimension_x + 1, body_bottom + 1],
        ],
        [
            [vertical_dimension_x - 1, body_top - 1],
            [vertical_dimension_x + 1, body_top + 1],
        ],
    ]
    for dimension_line in dimension_lines:
        _add_dimension_line(thing, dimension_line[0], dimension_line[1])

    dimensions_mm = thing.get("dimensions_mm", {})
    length_text = _format_dimension_mm(dimensions_mm.get("length", 1.6))
    width_text = _format_dimension_mm(dimensions_mm.get("width", 0.8))

    component_type = thing.get("taxonomy_2", "")
    package = svg.package_token(thing)
    if component_type == "ic":
        ic_dimensions = thing.get("ic_dimensions_mm", {})
        length_text = _format_dimension_range_mm(
            ic_dimensions.get("body_length_min"),
            ic_dimensions.get("body_length_max"),
            ic_dimensions.get("body_length", dimensions_mm.get("length", 1.6)),
        )
        width_text = _format_dimension_range_mm(
            ic_dimensions.get("body_width_min"),
            ic_dimensions.get("body_width_max"),
            ic_dimensions.get("body_width", dimensions_mm.get("width", 0.8)),
        )

        # SOP and TI SOT are displayed in the datasheet's portrait top view.
        if package in ["sop_16", "sot_23_5", "sot_23_6"] or package.startswith(
            "tssop_"
        ):
            length_text, width_text = width_text, length_text
    if component_type == "transistor" and package in ["sot_23", "sot_523"]:
        transistor_dimensions = thing.get("transistor_dimensions_mm", {})
        length_text = _format_dimension_range_mm(
            transistor_dimensions.get("overall_width_minimum"),
            transistor_dimensions.get("overall_width_maximum"),
            transistor_dimensions.get(
                "overall_width_nominal", dimensions_mm.get("width", 2.6)
            ),
        )
        width_text = _format_dimension_range_mm(
            transistor_dimensions.get("body_length_minimum"),
            transistor_dimensions.get("body_length_maximum"),
            transistor_dimensions.get(
                "body_length_nominal", dimensions_mm.get("length", 2.9)
            ),
        )
    if component_type == "transistor" and package == "sot_363_6":
        transistor_dimensions = thing.get("transistor_dimensions_mm", {})
        length_text = _format_dimension_range_mm(
            transistor_dimensions.get("body_length_minimum"),
            transistor_dimensions.get("body_length_maximum"),
            transistor_dimensions.get(
                "body_length_nominal", dimensions_mm.get("length", 2.15)
            ),
        )
        width_text = _format_dimension_range_mm(
            transistor_dimensions.get("overall_width_minimum"),
            transistor_dimensions.get("overall_width_maximum"),
            transistor_dimensions.get(
                "overall_width_nominal", dimensions_mm.get("width", 2.1)
            ),
        )
    if thing.get("package_drawing"):
        length_text = _format_dimension_mm(thing["package_drawing"]["body"][0])
        width_text = _format_dimension_mm(thing["package_drawing"]["body"][1])
        if show_titles:
            length_text = "body width " + length_text
            width_text = "body depth " + width_text
    elif show_titles:
        if component_type == "ic" and (
            package in ["sop_16", "sot_23_5", "sot_23_6"]
            or package.startswith("tssop_")
        ):
            length_text = f"body width {length_text}"
            width_text = f"body length {width_text}"
        elif component_type == "ic":
            length_text = f"body length {length_text}"
            width_text = f"body width {width_text}"
        elif component_type == "transistor" and package in ["sot_23", "sot_523"]:
            length_text = f"overall width {length_text}"
            width_text = f"body length {width_text}"
        elif component_type == "transistor" and package == "sot_363_6":
            length_text = f"body length {length_text}"
            width_text = f"overall width {width_text}"
        else:
            length_text = f"length {length_text}"
            width_text = f"width {width_text}"

    dimension_text_size = None
    if component_type in ["ic", "transistor"]:
        dimension_text_size = 2.3
    if component_type == "ic" and package == "sot_23_5":
        dimension_text_size = 1.8

    texts._add_text(
        thing,
        length_text,
        "label.dimension",
        [0, horizontal_dimension_y - 4.5, 0],
        size=dimension_text_size,
    )
    texts._add_text(
        thing,
        width_text,
        "label.dimension",
        [vertical_dimension_x + 5, 0, 0],
        size=dimension_text_size,
        rot=[0, 0, 90],
    )


def _get_ic_dimensions_mm(thing):
    """ic_dimensions_mm with fallbacks derived from the plain dimensions_mm.

    Parts populated before the ic dimension audit (or without one) still need
    correct proportions: body length/width come from dimensions_mm, and the
    lead-to-lead overall width grows by a typical 0.6 mm of lead per side.
    """
    ic_dimensions = dict(thing.get("ic_dimensions_mm") or {})
    if ic_dimensions:
        return ic_dimensions
    dimensions = thing.get("dimensions_mm", {})
    physical_length = float(dimensions.get("length", 0))
    physical_width = float(dimensions.get("width", 0))
    if physical_length > 0 and physical_width > 0:
        ic_dimensions["body_length"] = physical_length
        ic_dimensions["body_width"] = physical_width
        ic_dimensions.setdefault("overall_width", physical_width + 1.2)
    return ic_dimensions


def _get_assembly_drawing_dimensions(thing):
    """Return canvas and outline sizes on a simple ten-times millimetre grid."""

    if thing.get("package_drawing"):
        width, height = thing["package_drawing"]["overall"]
        return {
            "canvas_width": width * 10,
            "canvas_height": height * 10,
            "outline_width": width * 10,
            "outline_height": height * 10,
        }
    dimensions = thing.get("dimensions_mm", {})
    physical_length = float(dimensions.get("length", 10))
    physical_width = float(dimensions.get("width", 5))

    canvas_width = physical_length * 10
    canvas_height = physical_width * 10
    outline_width = canvas_width
    outline_height = canvas_height

    component_type = str(thing.get("taxonomy_2", ""))
    package = str(svg.package_token(thing))
    if component_type == "diode":
        package = str(thing.get("taxonomy_4", package))

    # Header drawings are vertical.  The board assembler can rotate the
    # unchanged SVG by 90 degrees when the KiCad footprint is horizontal.
    if component_type == "connector" and package == "header":
        canvas_width = physical_width * 10
        canvas_height = physical_length * 10
        outline_width = physical_length * 10
        outline_height = physical_width * 10

    # These package drawers follow the orientation used in their datasheets:
    # pins left/right for SOP and SOT, pins above/below for TSOT.
    if component_type in ["ic", "diode", "transistor"]:
        ic_dimensions = thing.get("ic_dimensions_mm", {})
        if component_type == "transistor" and package in ["sot_23", "sot_523"]:
            transistor_dimensions = thing.get("transistor_dimensions_mm", {})
            canvas_width = (
                float(
                    transistor_dimensions.get("overall_width_nominal", physical_width)
                )
                * 10
            )
            canvas_height = (
                float(transistor_dimensions.get("body_length_nominal", physical_length))
                * 10
            )
            outline_width = canvas_width
            outline_height = canvas_height
        elif package == "sot_363_6":
            # SC-70-6 is 2.0 mm along the pin row and 2.15 mm across it
            # including the leads, whichever component type lives inside.
            transistor_dimensions = thing.get("transistor_dimensions_mm", {})
            canvas_width = (
                float(transistor_dimensions.get("body_length_nominal", 2.0)) * 10
            )
            canvas_height = (
                float(transistor_dimensions.get("overall_width_nominal", 2.15)) * 10
            )
            outline_width = canvas_width
            outline_height = canvas_height
        elif component_type == "diode" and package == "sot_523":
            diode_dimensions = thing.get("diode_dimensions_mm", {})
            canvas_width = (
                float(diode_dimensions.get("overall_width", physical_length)) * 10
            )
            canvas_height = (
                float(diode_dimensions.get("body_length", physical_length)) * 10
            )
            outline_width = canvas_width
            outline_height = canvas_height
        elif package in ["sop_16", "sot_23_5", "sot_23_6"] or package.startswith(
            "tssop_"
        ):
            ic_dimensions = _get_ic_dimensions_mm(thing)
            canvas_width = (
                float(ic_dimensions.get("overall_width", physical_width)) * 10
            )
            canvas_height = (
                float(ic_dimensions.get("body_length", physical_length)) * 10
            )
            outline_width = canvas_width
            outline_height = canvas_height
        elif package == "tsot_23_5":
            canvas_width = float(ic_dimensions.get("body_length", physical_length)) * 10
            canvas_height = (
                float(ic_dimensions.get("overall_width", physical_width)) * 10
            )
            outline_width = canvas_width
            outline_height = canvas_height

    return {
        "canvas_width": canvas_width,
        "canvas_height": canvas_height,
        "outline_width": outline_width,
        "outline_height": outline_height,
    }
