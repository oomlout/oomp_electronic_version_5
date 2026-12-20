"""Shared SVG texts for electronic component drawings."""

from helper.dimension import drawing as svg
from helper.dimension import primitives


def _smd_main_marking(thing):
    """Mark standard chip resistors/capacitors without labelling other parts."""

    component_type = str(thing.get("taxonomy_2", ""))
    package = str(svg.package_token(thing))
    if (
        component_type == "transistor"
        and package == "sot_23"
        and thing.get("zcode_part_source")
        and thing.get("part_number_manufacturer")
        in {"DMG2305UX-7", "DMG2307L-7", "DMG3415U-7"}
    ):
        marking = thing.get("package_marking", {})
        return marking.get("text", "") if isinstance(marking, dict) else ""
    if (
        component_type == "ic"
        and thing.get("zcode_part_source")
        and thing.get("part_number_manufacturer") == "NCP1117ST50T3G"
    ):
        marking = thing.get("package_marking", {})
        return marking.get("text", "") if isinstance(marking, dict) else ""
    if (
        component_type == "resistor_array"
        and package == "4_x_0603_convex"
        and thing.get("zcode_part_source")
    ):
        marking = thing.get("package_marking", {})
        return marking.get("text", "") if isinstance(marking, dict) else ""
    standard_packages = {
        "0201",
        "0402",
        "0603",
        "0805",
        "1206",
        "1210",
        "1812",
        "2010",
        "2512",
    }
    if package not in standard_packages:
        return ""
    marking = thing.get("package_marking", {})
    if (
        component_type in ("capacitor", "resistor")
        and isinstance(marking, dict)
        and "text" in marking
    ):
        return marking["text"]
    # Sourced variants require explicit evidence: value codes differ by series,
    # tolerance and package, and some packages are deliberately unmarked.
    if thing.get("zcode_part_source"):
        return ""
    if component_type == "resistor":
        return svg._smd_resistor_marking(thing)
    if component_type == "capacitor":
        return svg._smd_capacitor_marking(thing)
    return ""


def _add_text(thing, text, style, pos, size=None, **kwargs):

    text_details = {
        "shape": "text",
        "style": style,
        "text": str(text),
        "pos": svg.copy.deepcopy(pos),
    }
    if size is not None:
        text_details["size"] = size
    text_details.update(kwargs)
    svg.opsvg.se(thing, **text_details)


def _get_bip_39_words(thing):
    words = thing.get("bip_39_3_word_array", [])
    if not isinstance(words, list) or len(words) == 0:
        words = str(thing.get("bip_39_3_word_space", "")).split()

    words_three = []
    for index in range(3):
        if index < len(words):
            words_three.append(str(words[index]))
        else:
            words_three.append("")
    return words_three


def _get_pin_labels(thing):

    pins = thing.get("pins", [])
    labels = []
    used_pin_keys = []

    if isinstance(pins, dict):
        # Numeric traversal keeps pin order predictable and easy to inspect.
        for pin_number in range(0, 100):
            pin_key = f"pin_{pin_number}"
            if pin_key in pins:
                pin = pins[pin_key]
                pin_name = str(pin.get("name", "")).strip()
                if pin_name == "":
                    pin_name = f"pin {pin.get('number', pin_number)}"
                labels.append(pin_name)
                used_pin_keys.append(pin_key)

        for pin_key in pins:
            if pin_key not in used_pin_keys:
                pin = pins[pin_key]
                pin_number = str(pin.get("number", len(labels) + 1))
                pin_name = str(pin.get("name", "")).strip()
                labels.append(pin_name if pin_name != "" else f"pin {pin_number}")

    if isinstance(pins, list):
        for index in range(len(pins)):
            pin = pins[index]
            if isinstance(pin, dict):
                pin_number = str(pin.get("number", index + 1))
                pin_name = str(pin.get("name", "")).strip()
                labels.append(pin_name if pin_name != "" else f"pin {pin_number}")

    pin_count = primitives._get_package_pin_count(thing)
    while len(labels) < pin_count:
        labels.append(f"pin {len(labels) + 1}")

    return labels


def _get_pin_label_map(thing):
    """Return pin names by their explicit datasheet pin number."""
    pin_label_map = {}
    pins = thing.get("pins", {})
    if isinstance(pins, dict):
        for pin_key in pins:
            pin = pins[pin_key]
            pin_number = str(pin.get("number", pin_key.replace("pin_", "")))
            pin_name = str(pin.get("name", "")).strip()
            if pin_name == "":
                pin_name = f"pin {pin_number}"
            pin_label_map[pin_number] = pin_name
    if isinstance(pins, list):
        for pin_index in range(len(pins)):
            pin = pins[pin_index]
            if isinstance(pin, dict):
                pin_number = str(pin.get("number", pin_index + 1))
                pin_name = str(pin.get("name", "")).strip()
                if pin_name == "":
                    pin_name = f"pin {pin_number}"
                pin_label_map[pin_number] = pin_name
    return pin_label_map


def _shorten_pin_name(pin_name):
    """Keep common electrical names compact enough for physical pad labels."""
    pin_name = str(pin_name).strip()
    replacements = [
        ["usb_negative", "D-"],
        ["usb_positive", "D+"],
        ["ground", "GND"],
    ]
    for replacement in replacements:
        pin_name = pin_name.replace(replacement[0], replacement[1])
    return pin_name


def _add_assembly_pin_labels(thing):
    """Put each pin name inside its recorded physical pad rectangle."""

    pin_label_map = _get_pin_label_map(thing)
    diagram_pin_positions = thing.get("diagram_pin_positions", [])

    for pin_record in diagram_pin_positions:
        if not isinstance(pin_record, dict):
            continue

        pin_number = str(pin_record.get("number", "")).strip()
        pin_name = str(pin_record.get("label", "")).strip()
        if pin_name == "":
            pin_name = pin_label_map.get(pin_number, f"pin {pin_number}")
        pin_name = _shorten_pin_name(pin_name)
        if pin_name == "":
            pin_name = f"pin {pin_number}"

        pin_pos = pin_record.get("pos", [0, 0, 0])
        pin_size = pin_record.get("size", [0, 0, 0])
        if not isinstance(pin_pos, list) or len(pin_pos) < 2:
            continue
        if not isinstance(pin_size, list) or len(pin_size) < 2:
            continue

        pin_width = abs(float(pin_size[0]))
        pin_height = abs(float(pin_size[1]))
        if pin_width <= 0 or pin_height <= 0:
            continue

        rotation = 0
        text_length_space = pin_width
        text_height_space = pin_height
        if pin_height > pin_width:
            rotation = 90
            text_length_space = pin_height
            text_height_space = pin_width

        # The estimates are intentionally simple constants so a maintainer can
        # easily make labels looser or tighter later.  No label is allowed to
        # extend past the rectangle merely to enforce a minimum font size.
        height_limited_size = text_height_space * 0.70
        length_limited_size = text_length_space * 0.88 / max(1, len(pin_name)) / 0.56
        label_size = min(height_limited_size, length_limited_size)

        _add_text(
            thing,
            pin_name,
            "label.pin_inside",
            svg.copy.deepcopy(pin_pos),
            size=label_size,
            rot=[0, 0, rotation],
        )


def _get_component_text_color(thing):
    # style_oomp is intentionally monochrome: white parts, black outlines/text.
    return "#000000"


def _add_square_pin_labels(thing):

    pin_labels = _get_pin_labels(thing)
    if len(pin_labels) == 0:
        return

    component_type = str(thing.get("taxonomy_2", ""))
    component_size = str(svg.package_token(thing))

    if component_type == "connector" and component_size in ["usb_a", "usb_c"]:
        connector_labels = []
        pins = thing.get("pins", {})
        if isinstance(pins, dict):
            for pin_index in range(1, 100):
                pin_key = f"pin_{pin_index}"
                if pin_key in pins:
                    pin = pins[pin_key]
                    pin_number = str(pin.get("number", pin_index))
                    pin_name = str(pin.get("name", f"pin {pin_number}"))
                    name_replacements = [
                        ["usb_negative", "D-"],
                        ["usb_positive", "D+"],
                    ]
                    for replacement in name_replacements:
                        pin_name = pin_name.replace(replacement[0], replacement[1])
                    connector_labels.append(f"{pin_number} {pin_name}")
        if len(connector_labels) > 0:
            pin_labels = connector_labels

    diagram_pin_positions = thing.get("diagram_pin_positions", [])
    if (
        component_type == "connector"
        and component_size == "header"
        and diagram_pin_positions
    ):
        label_size = min(2.2, max(0.7, 16.0 / len(pin_labels)))
        label_x = float(thing.get("diagram_outline_width", 4)) / 2 + 2
        for index in range(min(len(pin_labels), len(diagram_pin_positions))):
            pin_position = diagram_pin_positions[index]
            if isinstance(pin_position, dict):
                pin_position = pin_position.get("pos", [0, 0, 0])
            _add_text(
                thing,
                pin_labels[index],
                "label.pin",
                [label_x, pin_position[1], 0],
                size=label_size,
                halign="left",
            )
        return

    if (
        component_type in ["ic", "diode", "transistor"] or thing.get("package_drawing")
    ) and diagram_pin_positions:
        pin_label_map = _get_pin_label_map(thing)

        # SOP and TSSOP packages have dense long-edge pins.  Directly adjacent
        # text would overlap, so keep their two readable banks as the requested
        # close-pitch exception.
        if component_size.startswith(("soic_", "so_", "sop_", "tssop_")):
            side_details = [
                {"side": "left", "x": -12.5, "halign": "right"},
                {"side": "right", "x": 12.5, "halign": "left"},
            ]
            for side_detail in side_details:
                side_records = []
                for pin_record in diagram_pin_positions:
                    if pin_record.get("side", "") == side_detail["side"]:
                        side_records.append(pin_record)
                for pin_index in range(len(side_records)):
                    pin_record = side_records[pin_index]
                    pin_number = pin_record.get("number", "")
                    pin_name = pin_label_map.get(pin_number, f"pin {pin_number}")
                    label_y = 12 - pin_index * 18 / max(1, len(side_records) - 1)
                    _add_text(
                        thing,
                        pin_name,
                        "label.pin",
                        [side_detail["x"], label_y, 0],
                        size=1.6,
                        halign=side_detail["halign"],
                    )
            return

        # All other audited packages keep every title directly beside its pin.
        for pin_record in diagram_pin_positions:
            pin_number = pin_record.get("number", "")
            pin_name = pin_label_map.get(pin_number, f"pin {pin_number}")
            side = pin_record.get("side", "")
            pin_pos = pin_record.get("pos", [0, 0, 0])
            pin_size = pin_record.get("size", [0, 0, 0])
            label_size = 2.2
            if component_size.startswith("qfn"):
                label_size = 1.45
            if component_size == "tsot_23_5":
                label_size = 1.9
            if component_type == "diode":
                # Small diode packages have very little space between a pad and
                # the square diagram edge.  A simple character-count rule keeps
                # long names such as common_cathode visible and easy to adjust.
                character_count = max(1, len(pin_name))
                label_size = min(1.8, max(1.0, 17.0 / character_count))
            if component_type == "transistor":
                label_size = 2.0
                if component_size == "sot_363_6":
                    # Six long EBCEBC names share two very short package
                    # edges.  A direct character-count rule keeps every label
                    # beside its pad without colliding with the summary code.
                    label_size = min(1.4, max(0.85, 11.0 / max(1, len(pin_name))))

            if thing.get("package_drawing"):
                # Fit each label within its neighbours' pitch and the square's
                # title/code margins. Rows remain directly beside their pins.
                axis = 1 if side in ["left", "right"] else 0
                for neighbour in diagram_pin_positions:
                    if neighbour is pin_record or neighbour.get("side") != side:
                        continue
                    gap = abs(neighbour["pos"][axis] - pin_pos[axis])
                    if gap > 0.001:
                        label_size = min(label_size, gap * 0.65)
                available = 8.0
                if side == "top":
                    available = max(0.1, 17 - pin_pos[1] - pin_size[1] / 2 - 0.7)
                elif side == "bottom":
                    available = max(0.1, pin_pos[1] - pin_size[1] / 2 + 10 - 0.7)
                else:
                    available = max(0.1, 30 - abs(pin_pos[0]) - pin_size[0] / 2 - 0.6)
                label_size = min(label_size, available / max(1, len(pin_name) * 0.65))

            if side == "left":
                label_pos = [pin_pos[0] - pin_size[0] / 2 - 0.6, pin_pos[1], 0]
                _add_text(
                    thing,
                    pin_name,
                    "label.pin",
                    label_pos,
                    size=label_size,
                    halign="right",
                )
            elif side == "right":
                label_pos = [pin_pos[0] + pin_size[0] / 2 + 0.6, pin_pos[1], 0]
                _add_text(
                    thing,
                    pin_name,
                    "label.pin",
                    label_pos,
                    size=label_size,
                    halign="left",
                )
            elif side == "top":
                label_pos = [pin_pos[0], pin_pos[1] + pin_size[1] / 2 + 0.7, 0]
                _add_text(
                    thing,
                    pin_name,
                    "label.pin",
                    label_pos,
                    size=label_size,
                    halign="left",
                    rot=[0, 0, 90],
                )
            elif side == "bottom":
                label_pos = [pin_pos[0], pin_pos[1] - pin_size[1] / 2 - 0.7, 0]
                _add_text(
                    thing,
                    pin_name,
                    "label.pin",
                    label_pos,
                    size=label_size,
                    halign="right",
                    rot=[0, 0, 90],
                )
            elif side == "center":
                _add_text(
                    thing,
                    pin_name,
                    "label.pin",
                    [pin_pos[0], pin_pos[1], 0],
                    size=label_size,
                )
        return

    left_labels = []
    right_labels = []
    for index in range(len(pin_labels)):
        if index < (len(pin_labels) + 1) // 2:
            left_labels.append(pin_labels[index])
        else:
            right_labels.append(pin_labels[index])

    maximum_side_count = max(len(left_labels), len(right_labels))
    label_size = 2.8
    if maximum_side_count > 8:
        label_size = max(0.9, 18.0 / maximum_side_count)

    side_details = [
        {"labels": left_labels, "x": -13, "halign": "right"},
        {"labels": right_labels, "x": 13, "halign": "left"},
    ]
    for side_detail in side_details:
        labels = side_detail["labels"]
        if len(labels) == 1:
            y_positions = [3]
        else:
            y_positions = []
            for index in range(len(labels)):
                y_positions.append(12 - index * 18 / (len(labels) - 1))

        for index in range(len(labels)):
            _add_text(
                thing,
                labels[index],
                "label.pin",
                [side_detail["x"], y_positions[index], 0],
                size=label_size,
                halign=side_detail["halign"],
            )


def _get_name_lines(thing, maximum_characters=29):
    """Split a long part name into short, manually predictable lines."""
    display_name = thing.get("diagram_name") or thing.get("name_short", "")
    if display_name == "":
        display_name = thing.get("name", thing.get("id", "component"))
    words = str(display_name).split()
    lines = []
    current_line = ""

    for word in words:
        proposed_line = word if current_line == "" else f"{current_line} {word}"
        if len(proposed_line) <= maximum_characters:
            current_line = proposed_line
        else:
            if current_line != "":
                lines.append(current_line)
            current_line = word

    if current_line != "":
        lines.append(current_line)

    return lines[:3]


def _add_square_name(thing):
    name_lines = _get_name_lines(thing, maximum_characters=22)
    y_positions = [27, 23, 19]
    for index in range(len(name_lines)):
        _add_text(
            thing,
            name_lines[index],
            "label.name",
            [0, y_positions[index], 0],
        )


def _add_square_codes(thing):
    md5_6_alpha_upper = thing.get("md5_6_alpha_upper", "")
    if md5_6_alpha_upper == "":
        md5_6_alpha_upper = str(thing.get("md5_6_alpha", "")).upper()
    words = _get_bip_39_words(thing)
    bip_39_3_word = " ".join(words)
    _add_text(thing, md5_6_alpha_upper, "label.summary_code", [0, -14, 0])
    _add_text(thing, bip_39_3_word, "label.summary_words", [0, -21, 0])
