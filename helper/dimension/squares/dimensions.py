"""Dimension only supported spans, preserving reference and limit qualifiers."""
from math import isclose

from helper.dimension.a4 import Sheet
from helper.dimension.profiles import paper
from helper.dimension.profiles.model import fmt, positive
from .art import DIM, GUIDE, INK, METAL, box, dot, line, text


def arrow(x, y, angle, length=22):
    return (f'<path d="M0 0 L{length:g} -6 V6 Z" fill="{DIM}" '
            f'transform="translate({x:g} {y:g}) rotate({angle})"/>')


def horizontal(x, right, y, edge, value):
    sign = 1 if edge > y else -1
    s = "".join(line(u, edge-10*sign, u, y-11*sign, 2.5, GUIDE) for u in (x, right))
    mid = (x+right)/2
    size = min(44, (right-x-68)/(.61*len(value)))
    if size < 28:
        # The text sits above the dimension line on narrow bodies.
        s += line(x, y, right, y, 3, DIM)
        s += text(mid, y-12, value, min(36, 330/len(value)))
    else:
        gap = .31*size*len(value)
        s += line(x, y, mid-gap, y, 3, DIM) + line(mid+gap, y, right, y, 3, DIM)
        s += text(mid, y+size*.34, value, size)
    length = min(22, (right-x)/3)
    return s + arrow(x, y, 0, length) + arrow(right, y, 180, length)


def vertical(top, bottom, edge, value):
    x = edge+42
    s = "".join(line(edge+10, y, x+11, y, 2.5, GUIDE) for y in (top, bottom))
    length = min(22, (bottom-top)*.4)
    s += line(x, top, x, bottom, 3, DIM)
    s += arrow(x, top, 90, length) + arrow(x, bottom, -90, length)
    size = min(44, (577-x-16)/(.64*len(value)))
    return s + text(x+16, (top+bottom)/2+size*.34, value, size, INK, "start")


def projection(profile, face, x, y, scale):
    """Reuse the measured features from the A4 recipe, including hidden lines."""
    sheet = Sheet(mechanical=True)
    paper.projection(sheet, profile, face, 0, 0, scale/12)
    return f'<g transform="translate({x:g} {y:g}) scale(12)">' + "".join(sheet.elements) + "</g>"


def dimensions(profile, part, land, pitch):
    h = profile.height or 0
    scale = min(352/profile.length, (340 if h else 360)/(profile.width+h))
    w, d, h = [v*scale for v in (profile.length, profile.width, h)]
    x, y = 220-w/2, 309-(d+h+(50 if h else 0))/2

    reference = profile.sources.get("qualification") == "catalogue_reference"

    def value(key):
        number = fmt(getattr(profile, key))
        return number if reference else profile.labels.get(key) or number

    s = projection(profile, "plan", x, y, scale)
    s += horizontal(x, x+w, y-52, y, value("length")+(" mm REF" if reference else " mm"))
    s += vertical(y, y+d, x+w, value("width"))
    if h:
        top = y+d+50
        s += projection(profile, "side", x, top, scale)
        s += vertical(top, top+h, x+w, value("height"))
    elif reference and land:
        s += pitch_detail(part, land, pitch, profile, x, y, scale)
    return s


def pitch_detail(part, land, pitch, profile, x, y, k):
    """On a reference envelope use centre marks only, never guessed lead spans."""
    n = len(land.pads)
    header = part.get("header_dimensions_mm") or {}
    size = header.get("pin_square")
    if part.get("taxonomy_3") == "header" and positive(header.get("pin_pitch"), size):
        pitch = header["pin_pitch"]
        if (not 2 <= n <= 12 or size >= min(pitch, profile.width)
                or not isclose(n*pitch, profile.length, abs_tol=.01)
                or not all(abs(p.x-land.pads[0].x)<.001 and abs(p.y-land.pads[0].y-i*pitch)<.001
                           for i,p in enumerate(land.pads))):
            return ""
        count = n
    elif part.get("taxonomy_2") == "ic" and pitch and positive(part["dimensions_mm"].get("lead_pitch")):
        if not isclose(pitch, part["dimensions_mm"]["lead_pitch"], abs_tol=.001):
            return ""
        size, count = None, n//2
    else:
        return ""
    a = x+(profile.length-(count-1)*pitch)*k/2
    if a <= x or pitch*k < 25:
        return ""
    base = y+profile.width*k
    s = ""
    for i in range(count):
        u = a+i*pitch*k
        if size:
            s += box(u-size*k/2, y+(profile.width-size)*k/2, size*k, size*k, METAL, INK, 3)
        else:
            for edge, sign in ((y, 1), (base, -1)):
                s += line(u, edge, u, edge+sign*min(21, (base-y)/3), 4, DIM)
    if base < 423:
        u, v = a, a+pitch*k
        cy = base+46
        s += line(u-31, cy, v+31, cy, 3, DIM)+arrow(u, cy, 180)+arrow(v, cy, 0)
        for xx in (u,v):
            s += line(xx, base+9, xx, cy+12, 2.5, GUIDE)
        s += text(v+40, cy+12, fmt(pitch), 36, INK, "start")
    return s


def sot23(part, land):
    d = part.get("transistor_dimensions_mm") or {}
    if not land or part.get("taxonomy_3") != "sot_23" or len(land.pads) != 3:
        return
    keys = ("body_length_nominal", "body_width_nominal", "overall_width_nominal",
            "outer_pin_pitch", "lead_width_nominal")
    if not positive(*(d.get(key) for key in keys)):
        return
    length, width, span, step, lead = (d[key] for key in keys)
    a,b,c = sorted(land.pads, key=lambda p: (p.x, p.y))
    if (width < span and step+lead <= length and a.x == b.x < c.x
            and isclose(b.y-a.y, step, abs_tol=.001) and abs((a.y+b.y)/2-c.y)<.001):
        return dict(body_length=length, body_width=width, overall_width=span,
                    pin_pitch=step, pin_width=lead)


def gull_wing(d, count):
    """Body, outside span and centre pitch use separate witness lines."""
    length, width, span = d["body_length"], d["body_width"], d["overall_width"]
    k = min(300/span, 270/length)
    w, h, reach = width*k, length*k, span*k
    pitch, thick = d["pin_pitch"]*k, d["pin_width"]*k
    top = 277-h/2
    rows = (count+1)//2
    first = 277-(rows-1)*pitch/2
    left, right = 300-reach/2, 300+reach/2
    s = "".join(box(left, first+i*pitch-thick/2, reach/2 if count==3 else reach,
                    thick, METAL, INK, 4, 2) for i in range(rows))
    if count == 3:
        s += box(300, 277-thick/2, reach/2, thick, METAL, INK, 4, 2)
    s += box(300-w/2, top, w, h, "#f7f9fa", INK, 6, 6)
    s += dot(300-w/2+16, top+15, 6, INK)
    s += horizontal(300-w/2, 300+w/2, top-54, top, fmt(width))
    s += horizontal(left, right, top+h+52, 554-first+thick/2, fmt(span)+" mm")
    if count == 3:
        s += line(right, 277+thick/2+10, right, 554-first+thick/2+10, 2.5, GUIDE)
    for y in (top, top+h):
        s += line(300+w/2+10, y, right+60, y, 2.5, GUIDE)
    u = right+47
    s += line(u, top, u, top+h, 3, DIM)+arrow(u, top, 90)+arrow(u, top+h, -90)
    s += f'<g transform="translate({u+47:g} 277) rotate(-90)">'+text(0, 0, fmt(length), 38)+'</g>'
    u = left-50
    if pitch >= 14:
        for y in (first, first+pitch):
            s += line(u-12, y, left-10, y, 2.5, GUIDE)
        s += line(u, first-34, u, first+pitch+34, 3, DIM)
        s += arrow(u, first, -90)+arrow(u, first+pitch, 90)
        s += (f'<g transform="translate({u-20:g} {first+pitch/2:g}) rotate(-90)">'
              + text(0, 0, fmt(d["pin_pitch"]), 36)+'</g>')
    return s
