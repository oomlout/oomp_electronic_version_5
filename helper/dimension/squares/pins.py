"""Top views follow the verified front footprint. Never sort pins by name."""
from math import isclose
import re

from helper.dimension.a4 import Sheet
from helper.dimension.profiles.model import positive
from .art import BODY, INK, METAL, TEAL, box, dot, label, line, text


def dual_rows(land):
    """Require two opposed rows numbered counterclockwise from the top left."""
    if not land:
        return
    n = len(land.pads)
    if n < 4 or n % 2 or land.numbers != {str(i+1) for i in range(n)}:
        return
    pads = sorted(land.pads, key=lambda p: int(p.number))
    left, right = pads[:n//2], pads[n//2:][::-1]
    pitch = left[1].y-left[0].y
    if pitch <= 0 or right[0].x <= left[0].x:
        return
    for row in (left, right):
        for i, p in enumerate(row):
            if abs(p.x-row[0].x) > .001 or abs(p.y-left[0].y-i*pitch) > .001:
                return
    return pitch


def ic_dimensions(part, land, pitch):
    d = part.get("ic_dimensions_mm") or {}
    if not pitch or not re.fullmatch(r"(soic|sop|msop|ssop|tssop|vssop)_\d+(_wide)?",
                                     str(part.get("taxonomy_5"))):
        return
    if not all(positive(d.get(k)) for k in ("body_length", "body_width", "pin_pitch",
                                             "overall_width", "pin_width")):
        return
    if (isclose(d["pin_pitch"], pitch, abs_tol=.001)
            and d["body_width"] < d["overall_width"] and d["pin_width"] < pitch
            and (len(land.pads)//2-1)*pitch+d["pin_width"] <= d["body_length"]):
        return d


def chip(profile, family, mark):
    """Use the measured end bands where available, without inferring a marking."""
    w, h = 512, 256
    band = 96
    if profile:
        k = min(w/profile.length, 355/profile.width)
        w, h = profile.length*k, profile.width*k
        ends = [r for r in profile.features if r[:3] == ("plan", "rect", "metal")]
        band = ends[0][5]*k if len(ends) == 2 else w*.18
    x, y = 300-w/2, 286-h/2
    colour = BODY if family == "resistor" else "#d9b887"
    s = box(x, y, w, h, colour)
    for n, u in ((1, x), (2, x+w-band)):
        s += box(u, y, band, h, METAL, INK, 5)
        size = min(74, band*.86)
        s += text(u+band/2, 286+.34*size, n, size, "#005c61")
    s += box(x, y, w, h, "none", INK, 7)
    if mark:
        size = min(88, (w-2*band-22)/(.62*len(mark)))
        ink = "white" if family == "resistor" else INK
        s += text(300, 286+.32*size, mark, size, ink, mono=True)
        if profile and profile.sources.get("series", {}).get("overbar"):
            half = .3*size*len(mark)
            s += line(300-half, 286-.52*size, 300+half, 286-.52*size, size*.06, ink)
    return s


def two_rows(names, mark):
    """Package view for SO/DIP style rows, with readable names up to 24 pins."""
    rows = len(names)//2
    pitch = min(68, 448/rows)
    h = pitch*rows
    w = min(226, max(182, h*.78))
    size = min(35, pitch*.61)
    a = ""
    for i in range(rows):
        y = 275+pitch*(i-(rows-1)/2)
        for direction, n in ((-1, i+1), (1, rows*2-i)):
            end = 300 + direction*(w/2+53)
            a += box(min(end, 300), y-pitch*.17, w/2+53, pitch*.34, METAL, INK, 4, 2)
            name = names[str(n)]
            nsize = min(size, (min(end, 600-end)-21)/max(1, len(name.strip("~{}"))*.75))
            a += label(end+direction*12, y+nsize*.34, name, nsize,
                       "end" if direction < 0 else "start")
    a += box(300-w/2, 275-h/2, w, h, BODY, INK, 6, 7)
    a += dot(300-w/2+53, 275-h/2+pitch/2, 6, "white")
    for i in range(rows):
        y = 275+pitch*(i-(rows-1)/2)
        for direction, n in ((-1, i+1), (1, rows*2-i)):
            a += text(300+direction*(w/2-27), y+.33*size, n, size, "#a7eeed")
    if mark and rows % 2 == 0:
        ms = min(37, pitch*.56, (w-38)/(.63*len(mark)))
        a += text(300, 275+ms*.32, mark, ms, "white", mono=True)
    return a


def pad_map(land, names):
    """Use actual front copper and fabrication contours for irregular or dense layouts."""
    sheet = Sheet()
    scale = min(53/land.width, 46/land.height)
    land.draw(sheet, 30, 27.5, scale, numbered=False)
    s = '<g transform="scale(10)">' + "".join(sheet.elements) + "</g>"
    for p in land.pads:
        if p.number:
            value = p.number
            if len(land.pads) == 3 and set(names) == land.numbers and set(names.values()) in (
                    {"G", "D", "S"}, {"B", "C", "E"}):
                value += " " + names[p.number]
            size = min(50, min(p.width, p.height)*scale*9, p.width*scale*9/(.65*len(value)))
            x, y = 300+(p.x-land.cx)*scale*10, 275+(p.y-land.cy)*scale*10
            s += text(x, y+size*.34, value, size, INK, mono=True)
    return s


def layout(part, land, profile, names, pitch):
    family = part.get("taxonomy_2")
    mark = str((part.get("display_render") or {}).get("marking") or "")
    if profile:
        mark = profile.sources.get("series", {}).get("marking") or mark
    if not isinstance(mark, str) or not re.fullmatch(r"[\w.+/-]{1,14}", mark):
        mark = ""
    if family in ("resistor", "capacitor") and str(part.get("taxonomy_3")).isdigit():
        if not land or land.numbers == {"1", "2"}:
            return chip(profile, family, mark)
    if not land or not land.numbers:
        return
    if (family == "ic" and pitch and len(land.pads) <= 24 and set(names) == land.numbers
            and all(re.fullmatch(r"(?:~\{)?[\w+./-]{1,10}\}?", n) for n in names.values())):
        return two_rows(names, mark)
    if (family in ("diode", "led") and len(land.pads) == 2 and set(names) == land.numbers
            and set(names.values()) == {"K", "A"}):
        left, right = sorted(land.pads, key=lambda p: p.x)
        if abs(left.y-right.y)<.01 and left.x < right.x:
            s = box(65, 232, 470, 86, METAL, INK, 6)
            s += box(147, 168, 306, 214, BODY if family == "diode" else "#edf2f3", INK, 6, 6)
            cathode = names[left.number] == "K"
            s += box(182 if cathode else 398, 172, 20, 206, "white" if family=="diode" else TEAL)
            if family == "led":
                s += dot(300, 275, 64, "#f5df98", INK, 4)
            for x, pad in ((102, left), (498, right)):
                s += text(x, 290, pad.number, 44, TEAL) + text(x, 399, names[pad.number], 40)
            return s
    return pad_map(land, names)
