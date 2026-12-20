"""Shared SVG views for electronic component drawings."""

from helper.dimension import annotations
from helper.dimension import drawing as svg
from helper.dimension import primitives
from helper.dimension import texts


def get_oomp_component_assembly(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    dimensions = annotations._get_assembly_drawing_dimensions(thing)
    thing["assembly_mode"] = True
    thing["svg_output_scale"] = 0.1
    primitives._add_assembly_bounds(
        thing,
        dimensions["canvas_width"],
        dimensions["canvas_height"],
    )
    outline_width, outline_height = svg._add_component_outline(
        thing,
        width=dimensions["outline_width"],
        height=dimensions["outline_height"],
    )

    marking = texts._smd_main_marking(thing)
    if marking:
        marking_pos = [0, 0, 0]
        texts._add_text(
            thing,
            marking,
            "label",
            marking_pos,
            # Keep three-character chip codes inside small 0603/0402 bodies.
            size=max(
                0.65, min(2.0, min(float(outline_width), float(outline_height)) * 0.55)
            ),
            halign="center",
            valign="middle",
        )

    # Keep the native pin-one point with the assembly SVG.  The project board
    # compiler uses it to choose between otherwise ambiguous 90/180 degree
    # orientations when matching the drawing to a KiCad footprint.
    pin_one_position = None
    pin_one_identifiers = ["1"]
    orientation_anchor = thing.get("diagram_orientation_anchor", {})
    if isinstance(orientation_anchor, dict):
        pin_one_position = orientation_anchor.get("pos")
        anchor_identifiers = orientation_anchor.get("identifiers", [])
        if isinstance(anchor_identifiers, list) and len(anchor_identifiers) > 0:
            pin_one_identifiers = [str(identifier) for identifier in anchor_identifiers]
    diagram_pin_positions = thing.get("diagram_pin_positions", [])
    if pin_one_position is None:
        for pin_position in diagram_pin_positions:
            if isinstance(pin_position, dict):
                if str(pin_position.get("number", "")) == "1":
                    pin_one_position = pin_position.get("pos")
                    break
            elif isinstance(pin_position, list) and pin_one_position is None:
                pin_one_position = pin_position

    # Every pad position rides along with the SVG so the project board can
    # choose the placement rotation by fitting the whole pin set, not just the
    # pin-one marker (whose off-centre position alone cannot separate a
    # rotation from its mirror when the drawing centre and the footprint
    # centre sit on opposite sides of the pad row).  The SVG's own bounding
    # box is the coordinate frame the renderer writes, so measure against that
    # rather than the nominal canvas; drawings whose pads overhang the body
    # would otherwise carry pin data offset by the overhang.
    flat_components = svg.opsvg._flatten(thing.get("svg_components", []))
    if len(flat_components) > 0:
        output_scale = float(thing.get("svg_output_scale", 1.0))
        bounding_box = svg.opsvg._bounding_box(flat_components)

        def assembly_svg_x(grid_x):
            return (float(grid_x) - bounding_box["xmin"]) * output_scale

        def assembly_svg_y(grid_y):
            return (bounding_box["ymax"] - float(grid_y)) * output_scale

        if isinstance(pin_one_position, list) and len(pin_one_position) >= 2:
            thing["assembly_pin_one_svg"] = {
                "x": assembly_svg_x(pin_one_position[0]),
                "y": assembly_svg_y(pin_one_position[1]),
                "identifiers": pin_one_identifiers,
            }

        pin_positions_svg = []
        for pin_record in diagram_pin_positions:
            if not isinstance(pin_record, dict):
                continue
            pin_pos = pin_record.get("pos")
            if not isinstance(pin_pos, list) or len(pin_pos) < 2:
                continue
            pin_positions_svg.append(
                {
                    "number": str(pin_record.get("number", "")),
                    "x": assembly_svg_x(pin_pos[0]),
                    "y": assembly_svg_y(pin_pos[1]),
                }
            )
        if len(pin_positions_svg) > 0:
            thing["assembly_pin_positions_svg"] = pin_positions_svg


def get_oomp_component_assembly_pins(thing, **kwargs):
    """Physical assembly drawing with every available pin name in its pad."""

    get_oomp_component_assembly(thing, **kwargs)
    texts._add_assembly_pin_labels(thing)


def get_oomp_component_top(thing, **kwargs):
    """Connector top view; this is also the basis of the main diagrams."""

    primitives._use_style_oomp(thing, **kwargs)
    view_size = svg._get_connector_view_size(thing, "top")
    if svg._is_254_mm_through_hole_header(thing):
        # Header ``width`` follows the pin row (vertical in these diagrams),
        # so the display frame is deliberately transposed.
        primitives._add_diagram_bounds(
            thing, max(32, view_size[1] + 8), max(32, view_size[0] + 8)
        )
        svg._add_254_header_physical_outline(
            thing,
            width=view_size[0],
            height=view_size[1],
            pos=[svg._header_front_center_x(thing, view_size[0]), 0, 0],
        )
    else:
        primitives._add_diagram_bounds(
            thing, max(38, view_size[0] + 8), max(32, view_size[1] + 8)
        )
        svg._add_component_outline(thing, width=view_size[0], height=view_size[1])


def get_oomp_component_bottom(thing, **kwargs):
    """Connector PCB-facing view from its mechanical drawing."""

    primitives._use_style_oomp(thing, **kwargs)
    connector_type = str(svg.package_token(thing))
    view_size = svg._get_connector_view_size(thing, "bottom")
    if svg._is_254_mm_through_hole_header(thing):
        primitives._add_diagram_bounds(
            thing, max(32, view_size[1] + 8), max(32, view_size[0] + 8)
        )
        svg._add_254_header_bottom_view(thing, view_size[0], view_size[1])
    elif thing.get("package_drawing"):
        primitives._add_diagram_bounds(
            thing, max(38, view_size[0] + 8), max(32, view_size[1] + 8)
        )
        drawing = svg.copy.deepcopy(thing["package_drawing"])
        bottom = svg.copy.deepcopy(drawing.get("bottom", drawing))
        for pin in bottom["pins"]:
            pin[2] = -pin[2]
        for box in bottom.get("boxes", []):
            box[0] = -box[0]
        if (
            isinstance(bottom.get("body_offset"), list)
            and len(bottom["body_offset"]) >= 2
        ):
            bottom["body_offset"][0] = -bottom["body_offset"][0]
            bottom["body_offset"][1] = -bottom["body_offset"][1]
        thing["package_drawing"] = bottom
        svg._add_populated_package_outline(thing, view_size[0], view_size[1])
        thing["package_drawing"] = drawing
    elif connector_type == "usb_c":
        primitives._add_diagram_bounds(
            thing, max(38, view_size[0] + 8), max(32, view_size[1] + 8)
        )
        svg._add_usb_c_bottom_view(thing, view_size[0], view_size[1])
    elif connector_type == "usb_a":
        primitives._add_diagram_bounds(
            thing, max(38, view_size[0] + 8), max(32, view_size[1] + 8)
        )
        svg._add_usb_a_bottom_view(thing, view_size[0], view_size[1])
    elif connector_type == "easyc":
        primitives._add_diagram_bounds(
            thing, max(38, view_size[0] + 8), max(32, view_size[1] + 8)
        )
        svg._add_connector_outline(thing, view_size[0], view_size[1])
    elif connector_type == "header":
        primitives._add_diagram_bounds(
            thing, max(38, view_size[0] + 8), max(32, view_size[1] + 8)
        )
        svg._add_header_bottom_view(thing, view_size[0], view_size[1])


def get_oomp_component_side(thing, **kwargs):
    """Connector side elevation from datasheet height and lead dimensions."""

    primitives._use_style_oomp(thing, **kwargs)
    view_size = svg._get_connector_view_size(thing, "side")
    primitives._add_diagram_bounds(
        thing, max(38, view_size[0] + 8), max(32, view_size[1] + 8)
    )
    if svg._is_254_mm_through_hole_header(thing):
        svg._add_254_header_side_view(thing, view_size[0], view_size[1])
    elif thing.get("package_drawing", {}).get("side"):
        drawing = thing["package_drawing"]
        thing["package_drawing"] = drawing["side"]
        svg._add_populated_package_outline(thing, view_size[0], view_size[1])
        thing["package_drawing"] = drawing
    else:
        svg._add_connector_side_view(thing, view_size[0], view_size[1])


def get_oomp_component_outline(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    if svg._is_254_mm_through_hole_header(thing):
        view_size = svg._get_connector_view_size(thing, "top")
        primitives._add_diagram_bounds(
            thing, max(32, view_size[1] + 8), max(32, view_size[0] + 8)
        )
        svg._add_254_header_physical_outline(
            thing,
            width=view_size[0],
            height=view_size[1],
            pos=[svg._header_front_center_x(thing, view_size[0]), 0, 0],
        )
        return
    primitives._add_diagram_bounds(thing, 34, 20)
    svg._add_component_outline(thing, width=30, height=16)


def get_oomp_component_part_id(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    if svg._is_254_mm_through_hole_header(thing):
        label_y = svg._add_254_header_identity_base(thing)
        part_id = str(thing.get("part_id", "J1"))
        part_id_size = 6.0 if len(part_id) <= 3 else max(2.4, 18.0 / len(part_id))
        texts._add_text(
            thing,
            part_id,
            "label.part_id",
            [0, label_y, 0],
            size=part_id_size,
            color="#000000",
        )
        return
    primitives._add_diagram_bounds(thing, 34, 20)
    svg._add_component_outline(thing, width=30, height=16)

    part_id = str(thing.get("part_id", "R1"))
    part_id_size = 6.0
    if len(part_id) > 3:
        part_id_size = max(2.4, 18.0 / len(part_id))
    texts._add_text(
        thing,
        part_id,
        "label.part_id",
        [0, 0, 0],
        size=part_id_size,
        color=texts._get_component_text_color(thing),
    )


def get_oomp_component_md5_6_alpha(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    if svg._is_254_mm_through_hole_header(thing):
        label_y = svg._add_254_header_identity_base(thing)
        code = thing.get("md5_6_alpha_upper", str(thing.get("md5_6_alpha", "")).upper())
        texts._add_text(thing, code, "label.code", [0, label_y, 0], color="#000000")
        return
    primitives._add_diagram_bounds(thing, 34, 20)
    svg._add_component_outline(thing, width=30, height=16)
    texts._add_text(
        thing,
        thing.get(
            "md5_6_alpha_upper",
            str(thing.get("md5_6_alpha", "")).upper(),
        ),
        "label.code",
        [0, 0, 0],
        color=texts._get_component_text_color(thing),
    )


def get_oomp_component_bip_39_3_word(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    if svg._is_254_mm_through_hole_header(thing):
        label_y = svg._add_254_header_identity_base(thing, line_count=3)
        for index, word in enumerate(texts._get_bip_39_words(thing)):
            texts._add_text(
                thing,
                word,
                "label.word",
                [0, label_y - index * 3.4, 0],
                color="#000000",
            )
        return
    primitives._add_diagram_bounds(thing, 38, 24)
    svg._add_component_outline(thing, width=34, height=20)

    words = texts._get_bip_39_words(thing)
    word_y_positions = [5, 0, -5]
    for index in range(3):
        texts._add_text(
            thing,
            words[index],
            "label.word",
            [0, word_y_positions[index], 0],
            color=texts._get_component_text_color(thing),
        )


def get_oomp_component_square(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    primitives._add_square_background(thing)
    texts._add_square_name(thing)
    component_width = 22
    component_height = 10
    if svg._is_254_mm_through_hole_header(thing):
        component_width = svg._header_row_extent_for_slot(thing, 22.0)
    if thing.get("taxonomy_2", "") == "display" and svg.package_token(thing) == "tft":
        component_width = 16
        component_height = 20
    component_x = (
        svg._header_front_center_x(thing, component_width)
        if svg._is_254_mm_through_hole_header(thing)
        else 0
    )
    svg._add_component_outline(
        thing,
        width=component_width,
        height=component_height,
        pos=[component_x, 3, 0],
    )
    texts._add_square_codes(thing)


def get_oomp_component_square_pins(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    primitives._add_square_background(thing)
    texts._add_square_name(thing)
    component_width = 18
    component_height = 9
    if thing.get("taxonomy_2", "") == "connector" and svg.package_token(thing) in [
        "usb_a",
        "usb_c",
    ]:
        component_width = 22
        component_height = 13
    if (
        thing.get("taxonomy_2", "") == "connector"
        and svg.package_token(thing) == "header"
    ):
        component_width = svg._header_row_extent_for_slot(thing, 22.0)
        component_height = 10
    if thing.get("taxonomy_2", "") == "display" and svg.package_token(thing) == "tft":
        component_width = 16
        component_height = 20
    if thing.get("taxonomy_2", "") == "ic":
        package = svg.package_token(thing)
        package_sizes = {
            "qfn_16_3_mm_x_3_mm": [16, 14],
            "sop_16": [18, 18],
            "sot_23_6": [18, 16],
            "tsot_23_5": [20, 16],
        }
        if package in package_sizes:
            component_width = package_sizes[package][0]
            component_height = package_sizes[package][1]
    if thing.get("package_drawing") and not svg._is_254_mm_through_hole_header(thing):
        component_width = 24
        component_height = 18
    component_x = (
        svg._header_front_center_x(thing, component_width)
        if svg._is_254_mm_through_hole_header(thing)
        else 0
    )
    svg._add_component_outline(
        thing,
        width=component_width,
        height=component_height,
        pos=[component_x, 3, 0],
    )

    texts._add_square_pin_labels(thing)

    texts._add_square_codes(thing)


def get_oomp_component_dimensioned(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    if (
        thing.get("taxonomy_2", "") == "connector"
        and svg.package_token(thing) == "header"
        and thing.get("pcb_mountable") is not False
    ):
        svg._add_header_dimensions(thing, show_titles=False)
        return
    if thing.get("taxonomy_2", "") == "ic":
        primitives._add_diagram_bounds(thing, 72, 58)
    else:
        primitives._add_diagram_bounds(thing, 58, 44)
    body_width, body_height = svg._add_component_outline(thing, width=32, height=16)
    annotations._add_component_dimensions(
        thing, body_width, body_height, show_titles=False
    )
    if thing.get("pcb_mountable") is False:
        texts._add_text(thing, "Envelope only", "label.dimension", [0, 16, 0], size=2.5)


def get_oomp_component_dimensioned_titles(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    if (
        thing.get("taxonomy_2", "") == "connector"
        and svg.package_token(thing) == "header"
        and thing.get("pcb_mountable") is not False
    ):
        svg._add_header_dimensions(thing, show_titles=True)
        return
    if thing.get("taxonomy_2", "") == "ic":
        primitives._add_diagram_bounds(thing, 72, 58)
    else:
        primitives._add_diagram_bounds(thing, 58, 44)
    body_width, body_height = svg._add_component_outline(thing, width=32, height=16)
    annotations._add_component_dimensions(
        thing, body_width, body_height, show_titles=True
    )
    if thing.get("pcb_mountable") is False:
        texts._add_text(thing, "Envelope only", "label.dimension", [0, 16, 0], size=2.5)
