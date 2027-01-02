"""Compact electrical symbols. Reflow only unambiguous rectangular single units."""
from math import ceil, sqrt
import re
from xml.etree import ElementTree as ET

from helper.label.layout import quantity, token
from kicad_agents import kicad_sexpr as sx
from .art import INK, TEAL, box, dot, label, line, text


def symbol_data(path):
    if not path:
        return {}, None
    symbol = sx.child(sx.parse(path.read_text(encoding="utf8")), "symbol")
    if not symbol:
        return {}, None
    names, edges = {}, {0: [], 90: [], 180: [], 270: []}
    units = sx.children(symbol, "symbol")
    simple = sum(len(sx.children(u, "rectangle")) for u in units) == 1
    for unit in units:
        if any(sx.tag(el) not in ("", "pin", "rectangle") for el in unit):
            simple = False
        for pin in sx.children(unit, "pin"):
            num, name, at = sx.value(pin, "number"), sx.value(pin, "name"), sx.child(pin, "at")
            if num in names or not num:
                return {}, None
            names[num] = name
            if not at or len(at) < 4 or pin[2] != "line" or not re.fullmatch(
                    r"(?:~\{)?[\w+./-]{1,8}\}?", name) or len(num)>2:
                simple = False
                continue
            x, y, angle = map(float, at[1:4])
            if angle not in edges:
                simple = False
                continue
            edges[angle].append((-y if angle in (0, 180) else x, num))
    for side, items in edges.items():
        if len(items) > (10 if side in (0, 180) else 3) or len({u for u, _ in items}) != len(items):
            simple = False
        items.sort()
    return names, edges if simple and names else None


def block(names, edges):
    """Keep the order on each KiCad edge. Opposite labels share the interior."""
    s = box(105, 96, 390, 354, "#f8fbfb", INK, 6)
    for side in (0, 180):
        items = edges[side]
        direction = -1 if side == 0 else 1
        x = 105 if side == 0 else 495
        step = min(64, 262/max(len(items), 1))
        for i, (_, n) in enumerate(items):
            y = 273 + step*(i-(len(items)-1)/2)
            name = names[n]
            size = min(35, step*.64, 212/max(1, len(name.strip("~{}"))))
            s += line(x, y, x+74*direction, y, 5)
            s += text(x+direction*41, y-9, n, min(34, step*.75), TEAL)
            s += label(x-direction*17, y+size*.34, name, size, "start" if direction<0 else "end")
    for side in (270, 90):
        items = edges[side]
        y, direction = (96, -1) if side == 270 else (450, 1)
        for i, (_, n) in enumerate(items):
            x = 105+390*(i+.5)/len(items)
            size = min(35, 430/len(items)/len(names[n]))
            s += line(x, y, x, y+62*direction, 5)
            s += text(x-14, y+31*direction+11, n, 33, TEAL, "end")
            s += label(x, y-20 if direction==1 else y+44, names[n], size)
    return s


def passive(part):
    val = quantity(token(part.get("taxonomy_4"))).replace("Ohm", "Ω").replace("uF", "µF")
    s = ""
    if re.fullmatch(r"[\d.]+\s*[kMpnµm]?[ΩF]", val):
        s = text(300, 213, val, min(70, 620/len(val)))
    if part["taxonomy_2"] == "resistor":
        s += (f'<path d="M60 324 H210 l15 43 30 -86 30 86 30 -86 30 86 30 -86 15 43 H540" '
              f'fill="none" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>')
    else:
        for x, end in ((60, 273), (540, 327)):
            s += line(x, 329, end, 329, 11)+line(end, 250, end, 408, 13)
    return s+dot(60, 324 if part["taxonomy_2"]=="resistor" else 329, 14, "white", INK, 9)+dot(
        540, 324 if part["taxonomy_2"]=="resistor" else 329, 14, "white", INK, 9)


def diode(family, schottky):
    # Cathode bar at left, anode at right.
    s = line(63, 287, 537, 287, 10)+line(220, 200, 220, 374, 11)
    s += f'<path d="M380 202 V372 L220 287 Z" fill="white" stroke="{INK}" stroke-width="10"/>'
    if schottky:
        s += f'<path d="M220 200 h30 v23 M220 374 h-30 v-23" fill="none" stroke="{INK}" stroke-width="9"/>'
    if family=="led":
        for x in (284, 363):
            s += f'<path d="M{x} 181 l66 -66" stroke="{TEAL}" stroke-width="8"/>'
            s += f'<path d="M{x+76} 105 l-40 12 28 28 Z" fill="{TEAL}"/>'
    for x, name in ((63, "K"), (537, "A")):
        s += dot(x, 287, 13, "white", INK, 8)+text(x, 361, name, 40, TEAL)
    return s


def embedded(file, cx=300, cy=271, width=540, height=456, *, required_pins=None):
    """Fit an existing local vector drawing without a raster or external references."""
    root = ET.parse(file).getroot()
    if required_pins:
        positions = root.get("data-pin-positions", "").split("|")
        if {p.split("@")[0] for p in positions if "@" in p} != required_pins:
            return ""
    bounds = root.get("viewBox", "").replace(",", " ").split()
    if len(bounds) != 4:
        return ""
    x, y, w, h = map(float, bounds)
    if min(w, h) <= 0:
        return ""
    scale = min(width/w, height/h)
    tags = {"g", "path", "text", "rect", "polygon", "polyline", "circle", "line",
            "ellipse", "tspan", "title", "desc"}
    for el in root.iter():
        el.tag = el.tag.split("}")[-1]
        if el is not root and el.tag not in tags:
            return ""
        for key, value in list(el.attrib.items()):
            if (key.startswith("{") or key.lower().startswith("on") or key in ("id", "href")
                    or "url(" in value.lower() or "@import" in value.lower()):
                del el.attrib[key]
    contents = "".join(ET.tostring(c, encoding="unicode") for c in root if c.tag not in ("title", "desc"))
    return (f'<g transform="translate({cx:g} {cy:g}) scale({scale:g}) '
            f'translate({-x-w/2:g} {-y-h/2:g})">{contents}</g>') if contents else ""


def schematic(part, names, edges, units, data):
    f = part.get("taxonomy_2")
    if f in ("resistor", "capacitor") and str(part.get("taxonomy_3")).isdigit() and (
            not names or set(names)=={"1", "2"}):
        return passive(part)
    if names == {"1":"K", "2":"A"} and (f == "led" or (
            f == "diode" and part.get("taxonomy_3") in ("schottky", "rectifier", "switching"))):
        return diode(f, part.get("taxonomy_3")=="schottky")
    if f == "ic" and edges:
        return block(names, edges)
    if (f == "connector" and names and len(names)<=12
            and names=={str(i):f"Pin_{i}" for i in range(1,len(names)+1)}):
        step = min(78, 420/len(names))
        top = 270-step*len(names)/2
        s = box(265, top, 130, 540-2*top, "#f8fbfb", INK, 6)
        for i in range(len(names)):
            y = top+(i+.5)*step
            s += line(171, y, 310, y, 5)+dot(327, y, min(15, step*.3), "white", INK, 5)
            s += text(133, y+step*.18, i+1, min(44, step*.72), TEAL)
        return s
    legacy = data/"working_svg_schematic.svg"
    if legacy.is_file() and f != "ic" and not part.get("zcode_part_source"):
        drawing = embedded(legacy)
        if drawing:
            return drawing
    if units:
        columns = ceil(sqrt(len(units)))
        rows = ceil(len(units)/columns)
        drawings = [embedded(p.with_suffix(".svg"), (i%columns+.5)*550/columns+25,
                            (i//columns+.5)*470/rows+35, 536/columns, 456/rows)
                    for i, p in enumerate(units)]
        if all(drawings):
            return "".join(drawings)
