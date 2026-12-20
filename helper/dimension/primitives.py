"""Shared SVG primitives for electronic component drawings."""

from helper.dimension import drawing as svg


def _use_style_oomp(thing, **kwargs):
    """Load the project-local OOMP stylesheet for component diagrams."""

    stylesheet = kwargs.get("stylesheet", "style_oomp")
    styles_directory = svg.project_directory / "styles"
    thing["styles"] = svg.svg_styles.get_stylesheet(
        stylesheet,
        styles_dir=styles_directory,
    )

    part_styles = kwargs.get("part_styles", {})
    if isinstance(part_styles, dict) and part_styles:
        thing["styles"] = svg.svg_styles.merge(thing["styles"], part_styles)


def _add_diagram_bounds(thing, width, height):
    """Add the white background and fixed bounds used by every diagram."""

    svg.opsvg.se(
        thing,
        shape="rect",
        style="background",
        size=[width, height, 0],
        pos=[0, 0, 0],
    )


def _add_assembly_bounds(thing, width, height):
    """Retain predictable SVG bounds without adding an opaque page."""

    svg.opsvg.se(
        thing,
        shape="rect",
        style="canvas.transparent",
        size=[width, height, 0],
        pos=[0, 0, 0],
    )


def _add_square_background(thing, size=64):
    """Add the white square required by the square PNG diagrams."""

    svg.opsvg.se(
        thing,
        shape="rect",
        style="background",
        size=[size, size, 0],
        pos=[0, 0, 0],
    )


def _get_number_from_taxonomy(thing, taxonomy_names):
    for taxonomy_name in taxonomy_names:
        value = str(thing.get(taxonomy_name, ""))
        sections = value.split("_")
        for section in sections:
            if section.isdigit():
                return int(section)
    return 0


def _get_package_pin_count(thing):
    pins = thing.get("pins", {})
    if thing.get("pcb_mountable") is False and isinstance(pins, (dict, list)):
        return len(pins)  # Empty cable housings have cavities, not conductive pins.
    if isinstance(pins, dict) and len(pins) > 0:
        return len(pins)
    if isinstance(pins, list) and len(pins) > 0:
        return len(pins)

    component_type = thing.get("taxonomy_2", "")
    if component_type == "connector":
        pin_count = _get_number_from_taxonomy(thing, ["taxonomy_5", "taxonomy_6"])
        if pin_count > 0:
            return pin_count
    if component_type in ["diode", "ic", "transistor"]:
        pin_count = _get_number_from_taxonomy(
            thing,
            ["taxonomy_5"] if component_type == "ic" else ["taxonomy_3", "taxonomy_4"],
        )
        if pin_count > 0:
            return pin_count

    defaults = {
        "capacitor": 2,
        "crystal": 2,
        "diode": 2,
        "display": 16,
        "ferrite_bead": 2,
        "led": 2,
        "resistor": 2,
        "resistor_array": 8,
        "wire": 2,
    }
    return defaults.get(component_type, 0)


def _add_ic_pin(thing, pin_number, side, pin_pos, pin_size):
    """Draw one outlined IC pin and retain its exact label position."""

    svg.opsvg.se(
        thing,
        shape="rect",
        style="component.pad",
        css_class="pad",
        size=pin_size,
        pos=svg.copy.deepcopy(pin_pos),
    )
    thing["diagram_pin_positions"].append(
        {
            "number": str(pin_number),
            "side": side,
            "pos": svg.copy.deepcopy(pin_pos),
            "size": svg.copy.deepcopy(pin_size),
        }
    )
