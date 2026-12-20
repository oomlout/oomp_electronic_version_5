"""Drawing environment and compatibility calls for the original named primitives."""

from helper._framework.discovery import registry
from helper.catalogue import drawing, header
from component_taxonomy import package_token
import copy
import os
import sys
from pathlib import Path

# Keep this project's SVG helpers ahead of the sibling checkout, even if a
# launcher or a .pth file has changed sys.path before this module is imported.
project_directory = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_directory))

# Batch-launched Python may not load the user-site .pth file.
svg_candidates = [
    project_directory.parent / "oomlout_svg_version_5",
    Path(os.environ.get("USERPROFILE", "~")).expanduser()
    / "OneDrive/Documents/GitHub/oomlout_svg_version_5",
]
for svg_repository in svg_candidates:
    if (svg_repository / "opsvg.py").is_file():
        sys.path.append(str(svg_repository))
        break

# CairoSVG needs native Cairo DLLs on Windows. Inkscape includes them, but its
# bin directory is not necessarily on PATH in a batch-launched process.
if os.name == "nt":
    cairo_candidates = [
        Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Inkscape" / "bin",
        Path(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"))
        / "Inkscape"
        / "bin",
    ]
    for cairo_directory in cairo_candidates:
        if (cairo_directory / "libcairo-2.dll").is_file():
            os.environ["PATH"] = (
                str(cairo_directory) + os.pathsep + os.environ.get("PATH", "")
            )
            break

import opsvg
import svg_help
import svg_styles


def _add_resistor_outline(
    thing, body_width=22, body_height=10, pos=None, body_style="component.body"
):
    return (
        registry()
        .require("dimension/resistor_smd")
        .module()
        ._add_resistor_outline(thing, body_width, body_height, pos, body_style)
    )


def _add_yc164_array_outline(thing, width, height, pos=None):
    return (
        registry()
        .require("dimension/resistor_array")
        .module()
        ._add_yc164_array_outline(thing, width, height, pos)
    )


def _add_through_hole_resistor_outline(thing, width=32, height=9, pos=None):
    return (
        registry()
        .require("dimension/resistor_axial")
        .module()
        ._add_through_hole_resistor_outline(thing, width, height, pos)
    )


def _add_led_outline(thing, width=22, height=12, pos=None):
    return (
        registry()
        .require("dimension/led")
        .module()
        ._add_led_outline(thing, width, height, pos)
    )


def _add_capacitor_outline(thing, width=22, height=10, pos=None):
    return (
        registry()
        .require("dimension/capacitor")
        .module()
        ._add_capacitor_outline(thing, width, height, pos)
    )


def _add_crystal_outline(thing, width=24, height=14, pos=None):
    return (
        registry()
        .require("dimension/crystal")
        .module()
        ._add_crystal_outline(thing, width, height, pos)
    )


def _add_usb_a_connector_outline(thing, width=30, height=16, pos=None):
    return (
        registry()
        .require("dimension/connector")
        .module()
        ._add_usb_a_connector_outline(thing, width, height, pos)
    )


def _get_usb_c_pcb_pad_details():
    return (
        registry().require("dimension/connector").module()._get_usb_c_pcb_pad_details()
    )


def _add_usb_c_connector_outline(thing, width=30, height=16, pos=None):
    return (
        registry()
        .require("dimension/connector")
        .module()
        ._add_usb_c_connector_outline(thing, width, height, pos)
    )


def _is_254_mm_through_hole_header(thing):
    return header(thing)


def _header_dimensions(thing):
    return (
        registry().require("dimension/header_2_54").module()._header_dimensions(thing)
    )


def _header_row_extent_for_slot(thing, maximum_extent, minimum_extent=8.0):
    return (
        registry()
        .require("dimension/header_2_54")
        .module()
        ._header_row_extent_for_slot(thing, maximum_extent, minimum_extent)
    )


def _header_front_center_x(thing, row_extent):
    return (
        registry()
        .require("dimension/header_2_54")
        .module()
        ._header_front_center_x(thing, row_extent)
    )


def _add_254_header_physical_outline(thing, width=30, height=16, pos=None):
    return (
        registry()
        .require("dimension/header_2_54")
        .module()
        ._add_254_header_physical_outline(thing, width, height, pos)
    )


def _add_254_header_bottom_view(thing, width=30, height=16, pos=None):
    return (
        registry()
        .require("dimension/header_2_54")
        .module()
        ._add_254_header_bottom_view(thing, width, height, pos)
    )


def _add_254_header_side_view(thing, width=24, height=32, pos=None):
    return (
        registry()
        .require("dimension/header_2_54")
        .module()
        ._add_254_header_side_view(thing, width, height, pos)
    )


def _add_connector_outline(thing, width=30, height=16, pos=None):
    return (
        registry()
        .require("dimension/connector")
        .module()
        ._add_connector_outline(thing, width, height, pos)
    )


def _add_ic_pin_one_marker(thing, package, body_width, body_height, pos):
    return (
        registry()
        .require("dimension/ic")
        .module()
        ._add_ic_pin_one_marker(thing, package, body_width, body_height, pos)
    )


def _add_ic_outline(thing, width=24, height=16, pos=None):
    return (
        registry()
        .require("dimension/ic")
        .module()
        ._add_ic_outline(thing, width, height, pos)
    )


def _add_display_outline(thing, width=30, height=16, pos=None):
    return (
        registry()
        .require("dimension/display")
        .module()
        ._add_display_outline(thing, width, height, pos)
    )


def _add_breadboard_outline(thing, width=32, height=16, pos=None):
    return (
        registry()
        .require("dimension/breadboard")
        .module()
        ._add_breadboard_outline(thing, width, height, pos)
    )


def _add_wire_outline(thing, width=32, height=10, pos=None):
    return (
        registry()
        .require("dimension/wire")
        .module()
        ._add_wire_outline(thing, width, height, pos)
    )


def _add_slot_outline(thing, width, height, style, pos):
    return (
        registry()
        .require("dimension/mounting_hole")
        .module()
        ._add_slot_outline(thing, width, height, style, pos)
    )


def _add_mounting_hole_outline(thing, width=16, height=16, pos=None):
    return (
        registry()
        .require("dimension/mounting_hole")
        .module()
        ._add_mounting_hole_outline(thing, width, height, pos)
    )


def _add_populated_package_outline(thing, width, height, pos=None):
    return (
        registry()
        .require("dimension/package")
        .module()
        ._add_populated_package_outline(thing, width, height, pos)
    )


def _add_component_outline(thing, width=22, height=10, pos=None):
    """Use the same selection rules as the helper gallery."""
    helper, _ = registry().select("dimension", dict(thing, drawing=drawing(thing)))
    options = {} if pos is None else {"pos": pos}
    return helper.run(thing=thing, width=width, height=height, **options)


def _smd_resistor_marking(thing):
    return (
        registry()
        .require("dimension/resistor_smd")
        .module()
        ._smd_resistor_marking(thing)
    )


def _smd_capacitor_marking(thing):
    return (
        registry().require("dimension/capacitor").module()._smd_capacitor_marking(thing)
    )


def _add_header_dimensions(thing, show_titles=False):
    return (
        registry()
        .require("dimension/header_2_54")
        .module()
        ._add_header_dimensions(thing, show_titles)
    )


def _get_connector_view_size(thing, view_name):
    return (
        registry()
        .require("dimension/connector")
        .module()
        ._get_connector_view_size(thing, view_name)
    )


def _add_usb_c_bottom_view(thing, width, height, pos=None):
    return (
        registry()
        .require("dimension/connector")
        .module()
        ._add_usb_c_bottom_view(thing, width, height, pos)
    )


def _add_usb_a_bottom_view(thing, width, height, pos=None):
    return (
        registry()
        .require("dimension/connector")
        .module()
        ._add_usb_a_bottom_view(thing, width, height, pos)
    )


def _add_header_bottom_view(thing, width, height, pos=None):
    return (
        registry()
        .require("dimension/connector")
        .module()
        ._add_header_bottom_view(thing, width, height, pos)
    )


def _add_connector_side_view(thing, width, height, pos=None):
    return (
        registry()
        .require("dimension/connector")
        .module()
        ._add_connector_side_view(thing, width, height, pos)
    )


_BAND_COLOURS = [
    "#1a1a1a",  # 0 black
    "#7b3f00",  # 1 brown
    "#d62728",  # 2 red
    "#e8590c",  # 3 orange
    "#f2c400",  # 4 yellow
    "#2b8a3e",  # 5 green
    "#1971c2",  # 6 blue
    "#9c36b5",  # 7 violet
    "#868e96",  # 8 grey
    "#f8f9fa",  # 9 white
]
_BAND_GOLD = "#c9a227"
_BAND_SILVER = "#c0c0c0"


def _quarter_watt_resistance_value(thing):
    return (
        registry()
        .require("dimension/resistor_axial")
        .module()
        ._quarter_watt_resistance_value(thing)
    )


def _resistor_band_colours(ohms):
    return (
        registry()
        .require("dimension/resistor_axial")
        .module()
        ._resistor_band_colours(ohms)
    )


def _add_schematic_axial_resistor(thing, show_labels, color_bands=True):
    return (
        registry()
        .require("dimension/resistor_axial")
        .module()
        ._add_schematic_axial_resistor(thing, show_labels, color_bands)
    )


def _add_254_header_identity_base(thing, line_count=1):
    return (
        registry()
        .require("dimension/header_2_54")
        .module()
        ._add_254_header_identity_base(thing, line_count)
    )
