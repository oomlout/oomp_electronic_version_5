"""CLI and backwards-compatible exports for the component drawing helpers."""

import json
import os
import yaml
from helper.dimension.sheets import get_base
from helper.dimension.drawing import (
    copy,
    opsvg,
    svg_help,
    svg_styles,
    package_token,
    project_directory,
    _add_resistor_outline,
    _add_yc164_array_outline,
    _add_through_hole_resistor_outline,
    _add_led_outline,
    _add_capacitor_outline,
    _add_crystal_outline,
    _add_usb_a_connector_outline,
    _get_usb_c_pcb_pad_details,
    _add_usb_c_connector_outline,
    _is_254_mm_through_hole_header,
    _header_dimensions,
    _header_row_extent_for_slot,
    _header_front_center_x,
    _add_254_header_physical_outline,
    _add_254_header_bottom_view,
    _add_254_header_side_view,
    _add_connector_outline,
    _add_ic_pin_one_marker,
    _add_ic_outline,
    _add_display_outline,
    _add_breadboard_outline,
    _add_wire_outline,
    _add_slot_outline,
    _add_mounting_hole_outline,
    _add_populated_package_outline,
    _add_component_outline,
    _smd_resistor_marking,
    _smd_capacitor_marking,
    _add_header_dimensions,
    _get_connector_view_size,
    _add_usb_c_bottom_view,
    _add_usb_a_bottom_view,
    _add_header_bottom_view,
    _add_connector_side_view,
    _quarter_watt_resistance_value,
    _resistor_band_colours,
    _add_schematic_axial_resistor,
    _add_254_header_identity_base,
    _BAND_COLOURS,
    _BAND_GOLD,
    _BAND_SILVER,
)
from helper.dimension.primitives import (
    _use_style_oomp,
    _add_diagram_bounds,
    _add_assembly_bounds,
    _add_square_background,
    _get_number_from_taxonomy,
    _get_package_pin_count,
    _add_ic_pin,
)
from helper.dimension.texts import (
    _smd_main_marking,
    _add_text,
    _get_bip_39_words,
    _get_pin_labels,
    _get_pin_label_map,
    _shorten_pin_name,
    _add_assembly_pin_labels,
    _get_component_text_color,
    _add_square_pin_labels,
    _get_name_lines,
    _add_square_name,
    _add_square_codes,
)
from helper.dimension.annotations import (
    _format_dimension_mm,
    _format_dimension_range_mm,
    _add_dimension_line,
    _add_horizontal_dimension,
    _add_vertical_dimension,
    _get_dimension_label,
    _add_component_dimensions,
    _get_ic_dimensions_mm,
    _get_assembly_drawing_dimensions,
)
from helper.dimension.views import (
    get_oomp_component_assembly,
    get_oomp_component_assembly_pins,
    get_oomp_component_top,
    get_oomp_component_bottom,
    get_oomp_component_side,
    get_oomp_component_outline,
    get_oomp_component_part_id,
    get_oomp_component_md5_6_alpha,
    get_oomp_component_bip_39_3_word,
    get_oomp_component_square,
    get_oomp_component_square_pins,
    get_oomp_component_dimensioned,
    get_oomp_component_dimensioned_titles,
)
from helper.dimension.schematic import (
    _get_schematic_pin_records,
    _add_schematic_wire,
    _add_schematic_two_terminal,
    _schematic_pin_records,
    _is_one_line_connector,
    _schematic_layout,
    _schematic_symbol_extents,
    _add_schematic_box,
    _add_schematic_page,
    _add_schematic_pin_label,
    _transistor_symbol_kind,
    _add_schematic_transistor,
    _add_schematic_diode_array,
    _draw_schematic_symbol,
    get_oomp_component_schematic,
    get_oomp_component_schematic_pins,
    get_oomp_component_schematic_part_id,
    get_oomp_component_schematic_md5_6_alpha,
    get_oomp_component_schematic_bip_39_3_word,
    get_oomp_component_square_schematic,
)
from helper.dimension.sheets import (
    get_fill_in_the_blanks,
    get_a4_sheet,
    get_label_76x50,
    _default_label_boxes,
    get_internal_label_sheet,
)


def main(**kwargs):
    make_svg(**kwargs)


def make_svg(**kwargs):
    typ = svg_help.get_typ(**kwargs)
    oomp_mode = "project"
    # oomp_mode = "oobb"
    filt = kwargs.get("filter", "")
    build_variables = svg_help.get_build_variables(typ, filter=filt)
    if True:
        kwargs["filter"] = filt if filt != "" else build_variables["filter"]
        kwargs["save_type"] = build_variables["save_type"]
        kwargs["navigation"] = build_variables["navigation"]
        kwargs["overwrite"] = build_variables["overwrite"]
        kwargs["oomp_mode"] = oomp_mode
    parts = get_parts(kwargs, oomp_mode)

    kwargs["parts"] = parts

    svg_help.make_parts(**kwargs)

    if kwargs["navigation"]:
        oobb_style = False
        sort = svg_help.get_navigation_sort(oobb_style=oobb_style)
        svg_help.generate_navigation(sort=sort)


def get_parts(kwargs, oomp_mode):
    parts = []

    # load parts from parts/folder/working.yaml
    parts_directory = os.path.join(os.path.dirname(__file__), "parts")
    if not os.path.isdir(parts_directory):
        return parts

    for folder in os.listdir(parts_directory):
        folder_path = os.path.join(parts_directory, folder)
        if not os.path.isdir(folder_path):
            continue
        exact_part_id = str(kwargs.get("part_id", ""))
        filter_text = str(kwargs.get("filter", ""))
        if exact_part_id != "" and folder != exact_part_id:
            continue
        if exact_part_id == "" and filter_text != "" and filter_text not in folder:
            continue

        working_yaml_path = os.path.join(folder_path, "working.yaml")
        if not os.path.isfile(working_yaml_path):
            continue

        with open(working_yaml_path, "r", encoding="utf-8") as infile:
            loaded_part = yaml.safe_load(infile)

        if not isinstance(loaded_part, dict):
            continue
        taxonomy_1 = loaded_part.get("taxonomy_1", "")
        taxonomy_2 = loaded_part.get("taxonomy_2", "")
        is_supported_mechanical_part = (
            taxonomy_1 == "mechanical" and taxonomy_2 == "mounting_hole"
        )
        if taxonomy_1 != "electronic" and not is_supported_mechanical_part:
            continue

        # Apply the shared population definition to existing generated parts.
        # Future population runs write the same values into working.yaml.
        import working_oomp_populate_svg

        working_oomp_populate_svg.add_svg_details(loaded_part)

        # New recipes publish these two slots after CAD. Keep the full list on
        # disk for contact-sheet order, but never let the old SVG pass overwrite them.
        from helper.dimension import classic
        reserved = set(classic.VIEWS) if classic.enabled(loaded_part) else set()
        # After the first square publish, avoid overwriting its cached vectors
        # on every global SVG pass. Keep legacy-only slots for older recipes.
        manifest_path = os.path.join(folder_path, "data", "square_manifest.json")
        if os.path.isfile(manifest_path):
            with open(manifest_path, encoding="utf-8") as manifest:
                record = json.load(manifest)
            if record.get("id") == folder:
                for key in ("pins", "schematic"):
                    stem = "working_svg_square_" + key
                    if key in record["views"] and all(os.path.isfile(os.path.join(
                            folder_path, "data", stem + ext)) for ext in (".svg", ".png")):
                        reserved.add("square_" + key)
        if reserved:
            entries = loaded_part.get("svg_details") or []
            if isinstance(entries, dict):
                entries = [entries]
            loaded_part["svg_details"] = [
                entry for entry in entries if entry.get("filename_extra") not in reserved
            ]
            if not loaded_part["svg_details"]:
                continue
        svg_details_raw = loaded_part.get("svg_details")
        # Accept either a single dict or a list of dicts.
        if isinstance(svg_details_raw, list):
            # Use the first entry to derive kwargs / oobb_name; the full list
            # is kept intact in part["svg_details"] for make_svg_generic.
            svg_details = svg_details_raw[0] if svg_details_raw else {}
        elif isinstance(svg_details_raw, dict):
            svg_details = svg_details_raw
        else:
            continue  # no recognisable svg_details — skip

        part = loaded_part

        part_kwargs = copy.deepcopy(kwargs)
        part_kwargs.update(copy.deepcopy(loaded_part.get("kwargs", {})))
        _SD_META = {
            "svg_name",
            "filename_extra",
            "width",
            "height",
            "depth",
            "styles",
            "extra",
            "radius_name",
        }
        svg_details_safe = {
            k: v
            for k, v in svg_details.items()
            if k not in _SD_META
            or (k in ("width", "height", "depth") and isinstance(v, (int, float)))
        }
        part_kwargs.update(copy.deepcopy(svg_details_safe))

        # stylesheet name override from yaml: svg_details.stylesheet: "jazzy"
        if "stylesheet" in svg_details:
            part_kwargs["stylesheet"] = svg_details["stylesheet"]

        # per-part style overrides from yaml: svg_details.styles: {plate: {color: "#FF0000"}}
        yaml_styles = svg_details.get("styles", {})
        if isinstance(yaml_styles, dict) and yaml_styles:
            existing = part_kwargs.get("part_styles", {})
            part_kwargs["part_styles"] = (
                svg_styles.merge(
                    svg_styles.get_stylesheet(part_kwargs.get("stylesheet", "default")),
                    {**existing, **yaml_styles},
                )
                if not existing
                else {**existing, **yaml_styles}
            )

        part["kwargs"] = part_kwargs
        part["oobb_name"] = part.get(
            "oobb_name", svg_details.get("svg_name", "default")
        )

        if oomp_mode == "oobb":
            part["kwargs"]["oomp_size"] = part["oobb_name"]

        parts.append(part)

    return parts


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate OOMP component SVG and PNG diagrams."
    )
    parser.add_argument(
        "--filter",
        default="",
        help="Only generate parts containing this text in their ID.",
    )
    parser.add_argument(
        "--regenerate-pngs",
        action="store_true",
        help="Replace existing PNG files. Without this option existing PNGs are kept.",
    )
    arguments = parser.parse_args()
    kwargs = {
        "filter": arguments.filter,
        "regenerate_pngs": arguments.regenerate_pngs,
    }
    main(**kwargs)
