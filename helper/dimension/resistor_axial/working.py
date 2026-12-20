from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    _BAND_COLOURS,
    _BAND_GOLD,
    _BAND_SILVER,
    copy,
    opsvg,
)
from helper.dimension.schematic import (
    _add_schematic_wire,
)
from helper.dimension.texts import (
    _add_text,
)


def action(thing, width=22, height=10, pos=None):
    """Append the outline to the shared drawing and return its extents."""
    thing.setdefault("svg_components", [])
    return _add_through_hole_resistor_outline(thing, width, height, pos)


def _add_through_hole_resistor_outline(thing, width=32, height=9, pos=None):
    if pos is None:
        pos = [0, 0, 0]

    lead_lines = [
        [[-width / 2, 0], [-width / 2 + 6, 0]],
        [[width / 2 - 6, 0], [width / 2, 0]],
    ]
    for lead_line in lead_lines:
        opsvg.se(
            thing,
            shape="line",
            style="component.pin",
            p1=lead_line[0],
            p2=lead_line[1],
            pos=copy.deepcopy(pos),
        )

    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body_warm",
        size=[width - 12, height, 0],
        r=height / 2,
        pos=copy.deepcopy(pos),
    )
    return width, height


def _quarter_watt_resistance_value(thing):
    """Ohms parsed from the taxonomy ("10_ohm"); None when unreadable."""
    value = str(thing.get("taxonomy_4", "")).strip().removesuffix("_ohm")
    try:
        return float(value)
    except ValueError:
        return None


def _resistor_band_colours(ohms):
    """[digit, digit, multiplier] band colours for the four-band code.

    Zero-ohm jumpers get their single black band; unrepresentable values get
    no bands at all rather than a wrong code.
    """
    if ohms is None:
        return []
    if ohms == 0:
        return [_BAND_COLOURS[0]]
    value = float(ohms)
    exponent = 0
    while value >= 100 and exponent < 9:
        value /= 10.0
        exponent += 1
    while value < 10 and exponent > -2:
        value *= 10.0
        exponent -= 1
    first_digit = int(value // 10)
    second_digit = int(round(value - first_digit * 10))
    if second_digit == 10:
        first_digit, second_digit = first_digit + 1, 0
    if first_digit == 10:
        first_digit, second_digit = 1, 0
        exponent += 1
    if not (0 <= first_digit <= 9 and 0 <= second_digit <= 9):
        return []
    if exponent == -1:
        multiplier = _BAND_GOLD
    elif exponent == -2:
        multiplier = _BAND_SILVER
    elif 0 <= exponent <= 9:
        multiplier = _BAND_COLOURS[exponent]
    else:
        return []
    return [_BAND_COLOURS[first_digit], _BAND_COLOURS[second_digit], multiplier]


def _add_schematic_axial_resistor(thing, show_labels, color_bands=True):
    """Quarter-watt through-hole resistor with a clean, readable band code.

    The paint bands are deliberately un-stroked and the capsule outline is
    drawn last.  This keeps the colour code visually continuous while the
    black perimeter cleanly masks the ends at the curved body edge.
    """
    _add_schematic_wire(thing, [-16, 0], [-9, 0])
    _add_schematic_wire(thing, [9, 0], [16, 0])

    body_size = [18, 6.4, 0]
    body_radius = 2.9

    # White base layer: colours are added before the outline so bands do not
    # acquire the heavy black borders used by normal component-body geometry.
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        color="#FFFFFF",
        stroke="none",
        stroke_width=0,
        size=body_size,
        r=body_radius,
        pos=[0, 0, 0],
    )
    if color_bands:
        bands = _resistor_band_colours(_quarter_watt_resistance_value(thing))
        if len(bands) == 1:
            # Zero-ohm jumper: one black band in the middle of the body.
            positions, colours = [0.0], bands
        elif len(bands) == 3:
            # The first three value bands are a compact group; the tolerance
            # band is clearly separated at the right, as on an axial resistor.
            positions = [-5.1, -2.5, 0.1, 5.1]
            colours = bands + [_BAND_GOLD]
        else:
            positions, colours = [], []
        for x, colour in zip(positions, colours):
            opsvg.se(
                thing,
                shape="rect",
                color=colour,
                stroke="none",
                stroke_width=0,
                size=[1.25, body_size[1], 0],
                pos=[x, 0, 0],
            )

    # Draw the external line after the bands to contain them at the capsule's
    # shoulders without putting a border around every individual colour line.
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        color="none",
        stroke="#000000",
        stroke_width=0.8,
        size=body_size,
        r=body_radius,
        pos=[0, 0, 0],
    )
    if show_labels:
        _add_text(thing, "1", "label.pin", [-14.8, -2.0, 0], size=2.2)
        _add_text(thing, "2", "label.pin", [14.8, -2.0, 0], size=2.2)
