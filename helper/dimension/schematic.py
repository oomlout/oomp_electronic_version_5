"""Shared SVG schematic for electronic component drawings."""

from helper.dimension import drawing as svg
from helper.dimension import primitives
from helper.dimension import texts


def _get_schematic_pin_records(thing):
    """Ordered [{number, name}] records for the schematic symbol drawings."""

    pin_label_map = texts._get_pin_label_map(thing)
    if not pin_label_map:
        return []

    def pin_order(pin_number):
        try:
            return (0, float(pin_number), "")
        except (TypeError, ValueError):
            return (1, 0.0, str(pin_number))

    return [
        {"number": pin_number, "name": pin_label_map[pin_number]}
        for pin_number in sorted(pin_label_map, key=pin_order)
    ]


def _add_schematic_wire(thing, p1, p2):
    """One thin black schematic line (same weight as pin one markers)."""

    svg.opsvg.se(thing, shape="line", style="component.pin_one_line", p1=p1, p2=p2)


def _add_schematic_two_terminal(thing, kind, show_labels):
    """Classic two-terminal schematic line art with stubs to the borders."""

    _add_schematic_wire(thing, [-16, 0], [-6, 0])
    _add_schematic_wire(thing, [6, 0], [16, 0])
    if kind == "resistor":
        zigzag = [
            [-6, 0],
            [-5, -2.4],
            [-3, 2.4],
            [-1, -2.4],
            [1, 2.4],
            [3, -2.4],
            [5, 2.4],
            [6, 0],
        ]
        for start, end in zip(zigzag, zigzag[1:]):
            _add_schematic_wire(thing, start, end)
    elif kind == "capacitor":
        _add_schematic_wire(thing, [-1.5, -4.2], [-1.5, 4.2])
        _add_schematic_wire(thing, [1.5, -4.2], [1.5, 4.2])
    elif kind in ("diode", "led"):
        svg.opsvg.se(
            thing,
            shape="polygon",
            style="component.body",
            pos=[0, 0, 0],
            points=[[-4, -3.6], [-4, 3.6], [2, 0]],
        )
        _add_schematic_wire(thing, [2, -3.6], [2, 3.6])
        if kind == "led":
            for arrow_x in (0.2, 3.2):
                _add_schematic_wire(thing, [arrow_x, 4.2], [arrow_x + 2.2, 6.4])
                svg.opsvg.se(
                    thing,
                    shape="polygon",
                    style="component.pin_one_line",
                    pos=[0, 0, 0],
                    points=[
                        [arrow_x + 2.2, 6.4],
                        [arrow_x + 1.2, 6.1],
                        [arrow_x + 1.9, 5.4],
                    ],
                )
    elif kind == "crystal":
        _add_schematic_wire(thing, [-3.2, -4.2], [-3.2, 4.2])
        _add_schematic_wire(thing, [3.2, -4.2], [3.2, 4.2])
        svg.opsvg.se(
            thing,
            shape="rect",
            style="component.body",
            size=[3.6, 7.0, 0],
            pos=[0, 0, 0],
        )
    elif kind == "battery":
        # KiCad's Battery_Cell convention: unequal parallel plates, with the
        # longer positive plate on the left and the shorter negative plate on
        # the right.  Keeping this as line art makes coin cells read as power
        # sources instead of falling through to the resistor default.
        _add_schematic_wire(thing, [-6, 0], [-2.0, 0])
        _add_schematic_wire(thing, [2.0, 0], [6, 0])
        _add_schematic_wire(thing, [-1.8, -4.8], [-1.8, 4.8])
        _add_schematic_wire(thing, [1.8, -3.0], [1.8, 3.0])
    elif kind == "fuse":
        # Fuse symbols use a small rectangular link, not a resistance zigzag.
        svg.opsvg.se(
            thing,
            shape="rounded_rectangle",
            style="component.body",
            size=[8.0, 4.0, 0],
            r=0.8,
            pos=[0, 0, 0],
        )
        _add_schematic_wire(thing, [-4.0, 0], [4.0, 0])
    else:
        # Ferrite beads and anything else solid: a plain rectangle body.
        svg.opsvg.se(
            thing, shape="rect", style="component.body", size=[8, 6, 0], pos=[0, 0, 0]
        )
    if show_labels:
        records = _schematic_pin_records(thing)
        records = (
            records[:2]
            if len(records) >= 2
            else [
                {"number": "1", "name": "1"},
                {"number": "2", "name": "2"},
            ]
        )
        for record, x, halign in zip(records, (-14.8, 14.8), ("left", "right")):
            label = str(record.get("name", "")).strip() or str(record.get("number", ""))
            texts._add_text(
                thing, label, "label.pin", [x, -2.0, 0], size=2.2, halign=halign
            )


def _schematic_pin_records(thing):
    """Pin records for the schematic symbol, synthesised when undocumented.

    Headers and wires rarely carry a pin map, but their symbol still needs
    numbered pins: headers from the pin count in the taxonomy, jumper wires
    as the two ends of the run.
    """

    pin_records = _get_schematic_pin_records(thing)
    if pin_records:
        return pin_records
    pin_count = primitives._get_package_pin_count(thing)
    if thing.get("taxonomy_2", "") == "connector" and pin_count > 0:
        # Undocumented connector pins still read as "Pin 1", "Pin 2", ... beside
        # the symbol, matching how the physical part is counted.
        return [
            {"number": str(index + 1), "name": f"Pin {index + 1}"}
            for index in range(pin_count)
        ]
    if thing.get("taxonomy_2", "") == "wire" and pin_count == 2:
        return [{"number": "1", "name": ""}, {"number": "2", "name": ""}]
    return []


def _is_one_line_connector(thing):
    """Every connector (headers, JST, USB...) uses the KiCad connector symbol:
    all pins down one column instead of wrapped IC-style around the body."""
    return thing.get("taxonomy_2", "") == "connector"


def _schematic_layout(thing, pin_records, max_height=21.0):
    """(one_line, rows, box_height) for the schematic body rectangle."""
    count = len(pin_records)
    one_line = _is_one_line_connector(thing) and count > 0
    if one_line:
        rows = count
    else:
        left_count = (count + 1) // 2
        rows = max(left_count, count - left_count, 1)
    if max_height is None:
        box_height = max(8.0, rows * 3.8 + 3.0)
    else:
        box_height = max(8.0, min(max_height, rows * 3.8 + 3.0))
    return one_line, rows, box_height


def _schematic_symbol_extents(thing, max_height=21.0):
    """(top_y, bottom_y) the symbol will occupy, without drawing it."""
    if _transistor_symbol_kind(thing):
        # KiCad-style transistor line art (leads plus pin labels).
        return 9.4, -9.4
    pin_records = _schematic_pin_records(thing)
    boxed_types = ("ic", "transistor", "connector", "resistor_array", "display")
    if str(thing.get("taxonomy_2", "")) in boxed_types or len(pin_records) > 2:
        _, _, box_height = _schematic_layout(thing, pin_records, max_height)
        return box_height / 2, -box_height / 2
    # Two-terminal line art (including its LED arrows) stays within these.
    return 6.4, -4.2


def _add_schematic_box(thing, pin_records, show_labels, max_height=21.0):
    """Rectangular schematic body with pin stubs, KiCad style.

    Connectors put every pin down one side in a single column like the project
    schematics; everything else wraps the pins down the left and back up the
    right like a real IC, with the pin names inside the body.
    """

    count = len(pin_records)
    one_line, rows, box_height = _schematic_layout(thing, pin_records, max_height)
    left_count = count if one_line else (count + 1) // 2
    box_width = 18.0
    stub = 3.4
    svg.opsvg.se(
        thing,
        shape="rect",
        style="component.body",
        size=[box_width, box_height, 0],
        pos=[0, 0, 0],
    )
    step = box_height / (rows + 1)
    label_size = max(0.65, min(1.8, step * 0.62))
    number_size = max(0.65, min(1.8, step * 0.78))
    for index in range(left_count):
        if one_line:
            # KiCad connector symbols number pin 1 at the top of the column.
            y = box_height / 2 - step * (index + 1)
        else:
            y = -box_height / 2 + step * (index + 1)
        _add_schematic_wire(thing, [-box_width / 2 - stub, y], [-box_width / 2, y])
        if show_labels:
            _add_schematic_pin_label(
                thing,
                pin_records[index],
                [-box_width / 2 - stub - 0.6, y, 0],
                "left",
                # Connector names belong in the symbol body.  Keeping the
                # labels inside also prevents long imported library prefixes
                # from being clipped at the edge of the drawing.
                name_inside=True,
                name_size=label_size,
                number_size=number_size,
            )
    for index in range(count - left_count):
        pin = pin_records[left_count + index]
        # Right-side pins run bottom-up so the numbering wraps like a real IC.
        y = box_height / 2 - step * (index + 1)
        _add_schematic_wire(thing, [box_width / 2, y], [box_width / 2 + stub, y])
        if show_labels:
            _add_schematic_pin_label(
                thing,
                pin,
                [box_width / 2 + stub + 0.6, y, 0],
                "right",
                name_inside=True,
                name_size=label_size,
                number_size=number_size,
            )


def _add_schematic_page(thing, extra_bottom=0.0, base_height=24.0, max_height=21.0):
    """White page sized so the symbol (and detail text below it) never clips."""

    top_y, bottom_y = _schematic_symbol_extents(thing, max_height=max_height)
    height = max(base_height + extra_bottom, (top_y - bottom_y) + 7.0 + extra_bottom)
    pin_records = _schematic_pin_records(thing)
    one_line, _, _ = _schematic_layout(thing, pin_records, max_height)
    width = 38
    if one_line:
        # Connector pin names ("Pin 12", "usb_d_plus", ...) sit beside the
        # stubs, so the page grows to keep the longest label on the sheet.
        longest = max((len(str(pin.get("name", ""))) for pin in pin_records), default=0)
        width = max(width, 2 * (14.5 + longest * 1.05))
    primitives._add_diagram_bounds(thing, width, height)
    return bottom_y


def _add_schematic_pin_label(
    thing, pin, pos, side, name_inside=False, name_size=1.6, number_size=1.8
):
    """KiCad-style pin labelling: number just inside the body edge.

    IC-style symbols keep the pin names inside the body as well; connectors
    (one pin column) hang their names beside the stub instead, so the sparse
    column stays readable.
    """

    pin_number = str(pin.get("number", ""))
    pin_name = str(pin.get("name", "")).strip()
    if side == "left":
        texts._add_text(
            thing,
            pin_number,
            "label.pin",
            [pos[0] + 4.6, pos[1], 0],
            size=number_size,
            halign="left",
        )
        if pin_name and pin_name != pin_number:
            if name_inside:
                texts._add_text(
                    thing,
                    pin_name,
                    "label.pin",
                    [pos[0] + 7.0, pos[1], 0],
                    size=name_size,
                    halign="left",
                )
            else:
                texts._add_text(
                    thing,
                    pin_name,
                    "label.pin",
                    [pos[0] - 0.6, pos[1], 0],
                    size=name_size,
                    halign="right",
                )
    else:
        texts._add_text(
            thing,
            pin_number,
            "label.pin",
            [pos[0] - 4.6, pos[1], 0],
            size=number_size,
            halign="right",
        )
        if pin_name and pin_name != pin_number:
            if name_inside:
                texts._add_text(
                    thing,
                    pin_name,
                    "label.pin",
                    [pos[0] - 7.0, pos[1], 0],
                    size=name_size,
                    halign="right",
                )
            else:
                texts._add_text(
                    thing,
                    pin_name,
                    "label.pin",
                    [pos[0] + 0.6, pos[1], 0],
                    size=name_size,
                    halign="left",
                )


def _transistor_symbol_kind(thing):
    """KiCad-style line art applies to single three-pin BJTs and MOSFETs."""
    if str(thing.get("taxonomy_2", "")) != "transistor":
        return ""
    pin_records = _schematic_pin_records(thing)
    if len(pin_records) != 3:
        return ""
    names = {str(pin.get("name", "")).lower() for pin in pin_records}
    polarity = str(thing.get("taxonomy_5", ""))
    if {"base", "emitter", "collector"} <= names:
        return "pnp" if "pnp" in polarity else "npn"
    if {"gate", "source", "drain"} <= names:
        return "pmos" if "p_channel" in polarity else "nmos"
    return ""


def _add_schematic_transistor(thing, kind, show_labels):
    """Classic KiCad transistor line art: circle envelope, base/gate bar on
    the left, collector/drain leaving the top and emitter/source the bottom."""

    records = {
        str(pin.get("name", "")).lower(): pin for pin in _schematic_pin_records(thing)
    }
    is_bjt = kind in ("npn", "pnp")
    if is_bjt:
        left_name, top_name, bottom_name = "base", "collector", "emitter"
        svg.opsvg.se(
            thing, shape="circle", style="component.body", r=5.2, pos=[1.0, 0, 0]
        )
        _add_schematic_wire(thing, [-16, 0], [-1.4, 0])
        _add_schematic_wire(thing, [-1.4, -2.6], [-1.4, 2.6])
        _add_schematic_wire(thing, [-1.4, 1.5], [2.0, 3.3])
        _add_schematic_wire(thing, [2.0, 3.3], [2.0, 7.4])
        _add_schematic_wire(thing, [-1.4, -1.5], [2.0, -3.3])
        _add_schematic_wire(thing, [2.0, -3.3], [2.0, -7.4])
        # Emitter arrow: away from the base for NPN, toward it for PNP.
        start = [-1.4, -1.5]
        direction = [0.8838, -0.4680]
        if kind == "npn":
            apex = [1.83, -3.21]
            base_center = [apex[0] - 1.6 * direction[0], apex[1] - 1.6 * direction[1]]
        else:
            apex = [-1.23, -1.59]
            base_center = [apex[0] + 1.6 * direction[0], apex[1] + 1.6 * direction[1]]
        corners = [
            [base_center[0] + 0.6 * 0.4680, base_center[1] + 0.6 * 0.8838],
            [base_center[0] - 0.6 * 0.4680, base_center[1] - 0.6 * 0.8838],
        ]
    else:
        left_name, top_name, bottom_name = "gate", "drain", "source"
        svg.opsvg.se(
            thing, shape="circle", style="component.body", r=5.4, pos=[1.0, 0, 0]
        )
        _add_schematic_wire(thing, [-16, 0], [-3.0, 0])
        _add_schematic_wire(thing, [-3.0, -2.6], [-3.0, 2.6])
        _add_schematic_wire(thing, [-3.0, 0], [-1.8, 0])
        # Broken channel bars mark the enhancement-mode part.
        for y1, y2 in ((1.2, 2.8), (-0.8, 0.8), (-2.8, -1.2)):
            _add_schematic_wire(thing, [-1.8, y1], [-1.8, y2])
        _add_schematic_wire(thing, [-1.8, 2.8], [2.0, 2.8])
        _add_schematic_wire(thing, [-1.8, -2.8], [2.0, -2.8])
        _add_schematic_wire(thing, [2.0, -2.8], [2.0, 2.8])
        _add_schematic_wire(thing, [2.0, 2.8], [2.0, 7.4])
        _add_schematic_wire(thing, [2.0, -2.8], [2.0, -7.4])
        for y in (2.8, -2.8):
            svg.opsvg.se(
                thing,
                shape="circle",
                style="component.pin_one_line",
                r=0.32,
                pos=[2.0, y, 0],
            )
        # Channel arrow: toward the gate for N-channel, away for P-channel.
        if kind == "nmos":
            apex = [-1.2, 0.0]
            corners = [[0.2, 0.55], [0.2, -0.55]]
        else:
            apex = [0.2, 0.0]
            corners = [[-1.2, 0.55], [-1.2, -0.55]]
    svg.opsvg.se(
        thing,
        shape="polygon",
        style="component.body",
        color="#000000",
        pos=[0, 0, 0],
        points=[apex] + corners,
    )
    if show_labels:
        texts._add_text(
            thing, records[left_name]["number"], "label.pin", [-14.8, -2.2, 0], size=2.2
        )
        texts._add_text(thing, left_name, "label.pin", [-14.8, 2.2, 0], size=1.6)
        texts._add_text(
            thing,
            records[top_name]["number"],
            "label.pin",
            [3.2, 6.6, 0],
            size=2.2,
            halign="left",
        )
        texts._add_text(
            thing, top_name, "label.pin", [3.2, 8.4, 0], size=1.6, halign="left"
        )
        texts._add_text(
            thing,
            records[bottom_name]["number"],
            "label.pin",
            [3.2, -6.6, 0],
            size=2.2,
            halign="left",
        )
        texts._add_text(
            thing, bottom_name, "label.pin", [3.2, -8.4, 0], size=1.6, halign="left"
        )


def _add_schematic_diode_array(thing, show_labels):
    """Compact dual-TV S protection symbol for KiCad PRTR5V0U2X parts."""

    records = _schematic_pin_records(thing)
    box_width, box_height, stub = 18.0, 12.0, 3.4
    svg.opsvg.se(
        thing,
        shape="rect",
        style="component.body",
        size=[box_width, box_height, 0],
        pos=[0, 0, 0],
    )
    ys = [4.5, 1.5, -1.5, -4.5]
    for index, y in enumerate(ys):
        side = "left" if index < 2 else "right"
        x1, x2 = (
            (-box_width / 2 - stub, -box_width / 2)
            if side == "left"
            else (box_width / 2, box_width / 2 + stub)
        )
        _add_schematic_wire(thing, [x1, y], [x2, y])
        if show_labels and index < len(records):
            _add_schematic_pin_label(
                thing,
                records[index],
                [x1 - 0.6 if side == "left" else x2 + 0.6, y, 0],
                side,
                name_inside=True,
                name_size=1.35,
                number_size=1.5,
            )
    # Two TVS branches inside the body, keeping the library symbol's function
    # visible instead of drawing the SOT-143 package as a plain rectangle.
    for y in (3.0, -3.0):
        _add_schematic_wire(thing, [-5.2, y], [-2.8, y])
        svg.opsvg.se(
            thing,
            shape="polygon",
            style="component.body",
            pos=[0, 0, 0],
            points=[[-2.8, y - 1.3], [-2.8, y + 1.3], [0, y]],
        )
        _add_schematic_wire(thing, [0, y], [2.0, y])
        _add_schematic_wire(thing, [2.0, y - 1.3], [2.0, y + 1.3])
        _add_schematic_wire(thing, [2.0, y], [5.2, y])


def _draw_schematic_symbol(thing, show_labels, max_height=21.0, color_bands=True):
    """Dispatch the schematic symbol drawing for this component type."""

    pin_records = _schematic_pin_records(thing)
    component_type = str(thing.get("taxonomy_2", ""))
    if (
        component_type == "resistor_array"
        and thing.get("zcode_part_source")
        and thing.get("manufacturer") == "YAGEO"
        and str(thing.get("part_number_manufacturer", "")).startswith("YC164-")
        and thing.get("diagram_evidence")
    ):
        # Four separate resistors, using the actual datasheet pairs rather than
        # a generic eight-pin box which hides electrical connectivity.
        for index in range(4):
            y = 9 - 6 * index
            _add_schematic_wire(thing, [-16, y], [-5, y])
            _add_schematic_wire(thing, [5, y], [16, y])
            svg.opsvg.se(
                thing,
                shape="rect",
                style="component.body",
                size=[10, 3, 0],
                pos=[0, y, 0],
            )
            if show_labels:
                texts._add_text(
                    thing,
                    str(index + 1),
                    "label.dimension",
                    [-12, y + 1.5, 0],
                    size=1.8,
                )
                texts._add_text(
                    thing, str(index + 5), "label.dimension", [12, y + 1.5, 0], size=1.8
                )
        return
    if (
        str((thing.get("kicad") or {}).get("symbol", ""))
        == "Power_Protection:PRTR5V0U2X"
    ):
        _add_schematic_diode_array(thing, show_labels)
        return
    if component_type == "transistor":
        kind = _transistor_symbol_kind(thing)
        if kind:
            _add_schematic_transistor(thing, kind, show_labels)
            return
    boxed_types = ("ic", "transistor", "connector", "resistor_array", "display")
    if component_type in boxed_types or len(pin_records) > 2:
        _add_schematic_box(thing, pin_records, show_labels, max_height=max_height)
        return
    if component_type == "resistor" and "quarter_watt" in str(svg.package_token(thing)):
        svg._add_schematic_axial_resistor(thing, show_labels, color_bands=color_bands)
        return
    kind = {
        "resistor": "resistor",
        "ferrite_bead": "ferrite",
        "capacitor": "capacitor",
        "diode": "diode",
        "led": "led",
        "crystal": "crystal",
        "inductor": "ferrite",
        "battery": "battery",
        "fuse": "fuse",
    }.get(component_type, "")
    if (
        kind == ""
        and len(pin_records) == 2
        and component_type not in ("wire", "battery", "fuse")
    ):
        kind = "resistor"
    if kind == "":
        _add_schematic_box(thing, pin_records, show_labels, max_height=max_height)
    else:
        _add_schematic_two_terminal(thing, kind, show_labels)


def get_oomp_component_schematic(thing, **kwargs):
    """Clean schematic-style symbol drawing to sit beside the physical set."""

    primitives._use_style_oomp(thing, **kwargs)
    _add_schematic_page(thing, max_height=None)
    _draw_schematic_symbol(thing, show_labels=False, max_height=None)


def get_oomp_component_schematic_pins(thing, **kwargs):
    """Schematic symbol with every pin number (and name) labelled."""

    primitives._use_style_oomp(thing, **kwargs)
    _add_schematic_page(thing, max_height=None)
    _draw_schematic_symbol(thing, show_labels=True, max_height=None)


def get_oomp_component_schematic_part_id(thing, **kwargs):

    primitives._use_style_oomp(thing, **kwargs)
    bottom_y = _add_schematic_page(thing, extra_bottom=8.0, max_height=None)
    _draw_schematic_symbol(thing, show_labels=False, max_height=None, color_bands=False)
    part_id = str(thing.get("part_id", "R1"))
    part_id_size = 6.0
    if len(part_id) > 3:
        part_id_size = max(2.4, 18.0 / len(part_id))
    texts._add_text(
        thing, part_id, "label.part_id", [0, bottom_y - 4.6, 0], size=part_id_size
    )


def get_oomp_component_schematic_md5_6_alpha(thing, **kwargs):

    code = texts._get_md5_alpha(thing)
    primitives._use_style_oomp(thing, **kwargs)
    bottom_y = _add_schematic_page(thing, extra_bottom=8.0, max_height=None)
    _draw_schematic_symbol(thing, show_labels=False, max_height=None, color_bands=False)
    texts._add_text(
        thing,
        code,
        "label.code",
        [0, bottom_y - 4.6, 0],
    )


def get_oomp_component_schematic_bip_39_3_word(thing, **kwargs):

    words = texts._get_bip_39_words(thing)
    primitives._use_style_oomp(thing, **kwargs)
    pin_records = _schematic_pin_records(thing)
    one_line, rows, box_height = _schematic_layout(thing, pin_records, max_height=None)
    inside = str(thing.get("taxonomy_2", "")) == "connector" and one_line and rows >= 4
    # The page grows symmetrically above and below the symbol.
    bottom_y = _add_schematic_page(thing, extra_bottom=14.0 if inside else 26.0, max_height=None)
    _draw_schematic_symbol(thing, show_labels=False, max_height=None, color_bands=False)
    if inside:
        # Dense connector cards have enough body height for their identity
        # words.  Keeping them inside the symbol prevents the BIP text from
        # being mistaken for a clipped footer below the square.
        body_bottom = -box_height / 2
        for index, word in enumerate(words):
            texts._add_text(
                thing,
                word,
                "label.word",
                [0, body_bottom + 2.4 + (3 - index) * 2.5, 0],
                size=1.8,
            )
        return
    for index, word in enumerate(words):
        texts._add_text(
            thing,
            word,
            "label.word",
            [0, bottom_y - 4.6 - index * 3.4, 0],
        )


def get_oomp_component_square_schematic(thing, **kwargs):
    """Square summary card with the schematic symbol standing in for the
    physical outline: name banner, labelled symbol and identification codes."""

    primitives._use_style_oomp(thing, **kwargs)
    primitives._add_square_background(thing)
    texts._add_square_name(thing)
    _, rows, box_height = _schematic_layout(
        thing, _schematic_pin_records(thing), max_height=22.0
    )
    step = box_height / (rows + 1)
    # Dense connector symbols still need their pin names: suppressing them at
    # the 10-pin micro-SD pitch produced a blank square card.  The connector
    # label renderer uses the smaller row-aware text size inside the body.
    show_labels = (
        str(thing.get("taxonomy_2", ""))
        in ("connector", "ic", "display", "resistor_array")
        or step >= 2.5
    )
    _draw_schematic_symbol(thing, show_labels=show_labels, max_height=22.0)
    texts._add_square_codes(thing)
