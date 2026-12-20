from helper.dimension.preview import preview_example
from helper.dimension.drawing import (
    _add_resistor_outline,
    copy,
    opsvg,
    package_token,
)
from helper.dimension.texts import (
    _add_text,
)


def action(thing, width=22, height=10, pos=None):
    """Append the outline to the shared drawing and return its extents."""
    thing.setdefault("svg_components", [])
    return _add_capacitor_outline(thing, width, height, pos)


def _add_capacitor_outline(thing, width=22, height=10, pos=None):
    if pos is None:
        pos = [0, 0, 0]
    size = str(package_token(thing))
    style = str(thing.get("taxonomy_4", ""))

    if "diameter" in size or style == "electrolytic":
        diameter = min(width, height)
        _add_resistor_outline(
            thing,
            body_width=diameter + 6,
            body_height=diameter,
            pos=pos,
            body_style="component.body_dark",
        )
        opsvg.se(
            thing,
            shape="circle",
            style="component.body_dark",
            r=diameter / 2,
            pos=copy.deepcopy(pos),
        )
        plus_pos = copy.deepcopy(pos)
        plus_pos[0] -= diameter * 0.18
        _add_text(
            thing, "+", "label", plus_pos, size=max(3, diameter / 3), color="#FFFFFF"
        )
        return diameter + 6, diameter

    body_style = "component.body_warm"
    _add_resistor_outline(
        thing,
        body_width=width,
        body_height=height,
        pos=pos,
        body_style=body_style,
    )
    if style == "tantalum":
        stripe_pos = copy.deepcopy(pos)
        stripe_pos[0] -= width * 0.2
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=[1.5, height * 0.75, 0],
            pos=stripe_pos,
        )
    return width, height


def _smd_capacitor_marking(thing):
    """Return the three-digit capacitor code, expressed in pF."""
    raw = str(thing.get("taxonomy_4", "")).strip()
    units = {
        "pico_farad": 1.0,
        "nano_farad": 1000.0,
        "micro_farad": 1000000.0,
        "milli_farad": 1000000000.0,
    }
    for suffix, multiplier in units.items():
        if not raw.endswith(suffix):
            continue
        number = raw[: -len(suffix)].rstrip("_")
        try:
            value = float(number.replace("_", ".")) * multiplier
        except ValueError:
            return ""
        if value < 10:
            return f"{value:g}".replace(".", "R")
        exponent = 0
        scaled = value
        while scaled >= 100:
            scaled /= 10
            exponent += 1
        while scaled < 10:
            scaled *= 10
            exponent -= 1
        digits = int(round(scaled))
        if digits >= 100:
            digits //= 10
            exponent += 1
        return f"{digits:02d}{exponent}"
    return ""
