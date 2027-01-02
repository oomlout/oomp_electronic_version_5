"""Paper-space drawing views shared by focused previews and A4 sheets."""
from html import escape
from math import isfinite
import re

from helper.dimension.a4 import Sheet, DETAIL, fit_scale, ratio
from helper.dimension import can_envelope
from helper.label.layout import drawing_identity
from helper.dimension import profiles
from helper.dimension.profiles import paper


def compact(value, limit):
    text = " ".join(str(value or "").split())
    return text if len(text) <= limit else text[:limit-1] + "…"


def identity(part):
    family = part.get("taxonomy_2", "component").replace("_", " ").upper()
    order = part.get("part_number_manufacturer") or part.get("name_short") or family
    return family, str(order), str(part.get("manufacturer", "")).strip("-")


def number(value):
    return type(value) in (float, int) and isfinite(value) and value > 0


def measures(part):
    if part.get("diagram_geometry_unverified") or profiles.is_default(part):
        return {}
    dims = part.get("dimensions_mm")
    return {k: v for k, v in dims.items() if number(v)} if isinstance(dims, dict) else {}


def size_text(v):
    return f"{v:.2f}" if v == round(v, 2) else f"{v:g}"


def _body_limits(d):
    return (all(0 < d.get("minimum_" + k, 0) <= d.get("maximum_" + k, 0)
                for k in ("length", "width")) and "maximum_seated_height" in d
            and "length" not in d and "width" not in d)


def has_envelope(part, d):
    return {"length", "width"} <= d.keys() or can_envelope.supported(part, d) or _body_limits(d)


def view(sheet, width, height, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" '
            f'viewBox="0 0 {width} {height}"><title>{escape(title)}</title>'
            f'<rect width="{width}" height="{height}" fill="white"/>'
            + "\n".join(sheet.elements) + "</svg>")


def heading(s, part, title, width, height):
    family, order, maker = identity(part)
    s.caption(6, 8, title)
    s.text(width-6, 8, compact(order, 34), 3.6, mono=True, bold=True, anchor="end")
    s.rule(6, 12, width-6, 12)
    s.rule(6, height-12, width-6, height-12)
    s.text(6, height-5, f"OOMP  /  {family}", 3.15, mono=True, bold=True)
    phrase, code = drawing_identity(part)
    s.text(width-6, height-5, f"{phrase}   /   {code}", 3.2, mono=True, anchor="end")


def identification(part):
    s = Sheet()
    heading(s, part, "Identification", 180, 90)
    family, order, maker = identity(part)
    s.symbol(149, 23)
    s.text(7, 28, compact(maker, 42), 4.2)
    s.text(7, 42, compact(order, 30), 7.0, bold=True, mono=True)
    name = part.get("name_readable_override") or part.get("name_short") or family
    s.text(7, 52, compact(name, 67), 3.75)
    key = part["id"]
    for i in range(0, len(key), 72):
        s.text(7, 62 + 4.4*(i//72), key[i:i+72], 3.15, mono=True)
    return view(s, 180, 90, key)


def _envelope(s, part, d, cx, cy, max_w, max_h):
    """Length runs across the page. Do not imply registration to PCB axes."""
    if can_envelope.supported(part, d):
        return can_envelope.draw(s, part, d, cx, cy-5, max_w, max_h)
    limited = _body_limits(d)
    l, w = (d["maximum_length"], d["maximum_width"]) if limited else (d["length"], d["width"])
    h = d.get("height") or d.get("maximum_seated_height") or d.get("maximum_height")
    round_can = l == w == d.get("diameter")
    axial = part.get("taxonomy_2") == "resistor" and w == d.get("diameter")
    if axial:
        h = None
    scale = fit_scale(l, w+(h or 0), max_w, max_h-(18 if h else 0))
    width, depth = l*scale, w*scale
    left, right = cx-width/2, cx+width/2
    top = cy-(depth+(18+h*scale if h else 0))/2
    bottom = top+depth
    if round_can:
        s.circle(cx, top+depth/2, width/2)
        s.cross(cx, top+depth/2, width/2+3)
        s.horizontal(left, right, top+depth/2, top-9, "Ø"+size_text(l))
    else:
        s.rect(left, top, width, depth)
        if axial:
            s.axis(left-4, top+depth/2, right+4, top+depth/2)
        terminal = d.get("terminal_length")
        if terminal and 2*terminal < l and part.get("taxonomy_2") in ("capacitor", "resistor"):
            for x in (left+scale*terminal, right-scale*terminal):
                s.line(x, top, x, bottom, DETAIL)
        if limited:
            # Inner dashed rectangle is the lower body bound, not another feature.
            a, b = d["minimum_length"]*scale/2, d["minimum_width"]*scale/2
            mid = (top+bottom)/2
            s.path(f"M{cx-a:g} {mid-b:g}h{2*a:g}v{2*b:g}h{-2*a:g}Z", 0.23, dash="2 1")
        s.horizontal(left, right, top, top-9, size_text(l) + (" MAX" if limited else ""))
        s.vertical(top, bottom, right, right+10, ("Ø" if axial else "") + size_text(w)
                   + (" MAX" if limited else ""))
    if h and not axial:
        y = bottom+18
        s.rect(left, y, width, h*scale)
        if round_can:
            s.axis(cx, y-3, cx, y+h*scale+3)
        s.vertical(y, y+h*scale, right, right+10, size_text(h) + ("" if "height" in d else " MAX"))
    return ratio(scale)


def _dimensions_table(s, d, x, y, width):
    keys = [k for k in d if k not in ("length", "width", "height")]
    if _body_limits(d):
        keys = ["minimum_length", "minimum_width", "maximum_seated_height", "lead_pitch", "row_spacing"]
        keys = [k for k in keys if k in d]
    elif "terminal_span_max" in d and "base_length" in d:
        keys = [k for k in ("diameter", "height", "terminal_span_max", "lead_width", "terminal_gap") if k in d]
    if not keys:
        keys = list(d)
    for i, key in enumerate(keys[:5]):
        row = y + i*7.3
        label = key.replace("_", " ").capitalize()
        s.text(x, row, compact(label, int((width-18)/1.95)), 3.35)
        s.text(x+width, row, size_text(d[key]), 3.6, mono=True, anchor="end")
        s.line(x, row+1.9, x+width, row+1.9, 0.14, "#a2a8ab")


def _note(part, d):
    if _body_limits(d):
        return "Solid outline at maximum size. Dashed outline at minimum size."
    if can_envelope.supported(part, d):
        return "Square base in plan. Terminal span shown at maximum."
    return part.get("drawing_note")


def dimensions(part, land=None, profile=None):
    s, d = Sheet(mechanical=bool(profile)), measures(part)
    if profile:
        heading(s, part, profile.title + "   /   mm", 212, 144)
        scale = paper.draw(s, profile, 65, 75, 88, 76)
        s.rule(125, 17, 125, 117)
        s.caption(131, 24, "Measurements")
        s.text(206, 24, scale, 3.4, anchor="end", mono=True)
        paper.table(s, profile, 131, 35, 75)
        s.caption(131, 85, "Reference")
        import textwrap
        for index, line in enumerate(textwrap.wrap(profile.reference, width=36)[:3]):
            s.text(131, 93+index*5, line, 3.2, mono=True)
        note = profile.note or "Check manufacturer limits before fabrication."
        for index, line in enumerate(textwrap.wrap(note, width=37)):
            s.text(131, 111+index*5, line, 3.15)
        return view(s, 212, 144, part["id"])
    heading(s, part, "Component envelope   /   mm", 212, 144)
    scale = _envelope(s, part, d, 62, 78, 91, 83)
    s.caption(132, 23, "Measurements")
    _dimensions_table(s, d, 132, 33, 72)
    s.text(6, 22, f"Envelope   {scale}", 3.5, bold=True, mono=True)
    if land:
        pcb_scale = fit_scale(land.width, land.height, 66, 41)
        s.caption(132, 75, "PCB   /   front")
        s.text(204, 75, ratio(pcb_scale), 3.4, mono=True, anchor="end")
        land.draw(s, 168, 99, pcb_scale, False)
    s.text(6, 128, _note(part, d) or "Reference only. Check part notes for estimates and limits.", 3.35)
    return view(s, 212, 144, part["id"])


def placement(part, land, numbered):
    s = Sheet()
    # Expand the page for tall modules instead of rotating the KiCad axes.
    height = 245 if land.height > 1.4*land.width else 155
    heading(s, part, "PCB pad numbers" if numbered else "Placement reference", 210, height)
    scale = fit_scale(land.width, land.height, 182, height-52)
    land.draw(s, 105, (height-7)/2, scale, numbered)
    s.text(6, height-17, "Front   /   +X right   /   +Y down     ·     KiCad lands and available F.Fab geometry", 3.3)
    s.text(204, height-17, ratio(scale), 3.6, mono=True, anchor="end")
    return view(s, 210, height, part["id"])


def pin_table(part):
    """Logical pin names are useful even when there is no approved land pattern."""
    s = Sheet()
    pins = sorted(part["pins"].values(), key=lambda p: [
        int(t) if t.isdigit() else t for t in re.split(r"(\d+)", str(p["number"]))])
    rows = (len(pins)+1)//2
    height = 47 + 7*rows
    heading(s, part, "Pin schedule", 216, height)
    for column in range(2 if len(pins) > 1 else 1):
        x = 6+column*105
        for dx, label in ((0, "Pin"), (18, "Function"), (69, "Type")):
            s.caption(x+dx, 21, label)
        for i, pin in enumerate(pins[column*rows:(column+1)*rows]):
            y = 29 + 7*i
            s.line(x, y-5.1, x+98, y-5.1, 0.16, "#acb6ba")
            s.text(x, y, pin["number"], 3.45, mono=True, bold=True)
            s.text(x+18, y, compact(pin["name"], 24), 3.2, mono=True)
            s.text(x+69, y, compact(str(pin.get("type", "")).replace("_", " "), 14), 3)
    return view(s, 216, height, part["id"])


def engineering_sheet(part, land, pin_warning=False, profile=None):
    s, d = Sheet(mechanical=bool(profile)), measures(part)
    family, order, maker = identity(part)
    s.rule(166, 6, 166, 170)
    s.caption(11, 15, "01   " + (profile.title if profile else "Component envelope"))
    scale = (paper.draw(s, profile, 82, 90, 116, 104) if profile else
             _envelope(s, part, d, 82, 93, 121, 119))
    s.text(11, 164, profile.reference if profile else "Reference dimensions   /   length horizontal", 3.45)
    s.text(160, 164, scale, 3.6, mono=True, bold=True, anchor="end")
    if land:
        s.caption(171, 15, "02   PCB   /   front")
        pcb_scale = fit_scale(land.width, land.height, 106, 75)
        s.text(286, 15, ratio(pcb_scale), 3.5, mono=True, bold=True, anchor="end")
        land.draw(s, 228.5, 61, pcb_scale)
        caption = "Verify pin mapping" if pin_warning else "KiCad pad numbers"
        s.text(171, 109, caption + "    /    +X right    /    +Y down", 3.35)
        s.rule(166, 114, 291, 114)
        s.caption(171, 122, "03   Additional dimensions" if len(d) > 3 else "03   Dimensions")
        if profile:
            paper.table(s, profile, 171, 131, 115)
        else:
            _dimensions_table(s, d, 171, 131, 115)
    else:
        s.caption(171, 16, "02   Dimensions")
        if profile:
            paper.table(s, profile, 171, 28, 115)
        else:
            _dimensions_table(s, d, 171, 28, 115)
        s.text(171, 81, "PCB view omitted. See drawing record for details.", 3.45)
    phrase, code = drawing_identity(part)
    return s.finish(
        brand="OOMP Electronics", title=compact(order, 24),
        subtitle=compact(f"{family}    /    {maker}" if maker else family, 46),
        scale=scale, code=code, phrase=phrase,
        notes=[(profile.note if profile else _note(part, d)) or ("Includes estimates. Check part notes for limits." if any("estimat" in k for k in d)
               else "Reference only. See part notes for estimates and limits."),
               "Check the supplier drawing before fabrication.",
               "PCB and envelope views have independent orientations." if land else
               "Envelope only. No PCB pattern shown.",
               "Print at actual size. Use written dimensions."])
