"""Shared 600-unit drawing space. The bottom 70 units are for the lookup URL."""
from html import escape
import re

from helper.label.layout import drawing_identity

INK = "#121c21"
DIM = "#2c414a"
GUIDE = "#70858d"
TEAL = "#007378"
METAL = "#d1dde0"
BODY = "#303e46"


def text(x, y, s, size, colour=INK, anchor="middle", *, mono=False, bold=True):
    font = "Consolas, monospace" if mono else "Arial, sans-serif"
    return (f'<text x="{x:g}" y="{y:g}" font-family="{font}" font-size="{size:g}" '
            f'font-weight="{700 if bold else 400}" text-anchor="{anchor}" '
            f'fill="{colour}">{escape(str(s))}</text>')


def line(x, y, u, v, width=3, colour=INK):
    return (f'<path d="M{x:g} {y:g} L{u:g} {v:g}" stroke="{colour}" '
            f'stroke-width="{width:g}" fill="none"/>')


def dot(x, y, r, fill, stroke="none", width=0):
    return (f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{width:g}"/>')


def box(x, y, w, h, fill, stroke="none", width=0, radius=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{radius:g}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{width:g}"/>')


def label(x, y, name, size, anchor="middle", colour=INK):
    """KiCad ~{NAME} indicates an active-low signal."""
    active = re.fullmatch(r"~\{([^{}]+)\}", name)
    name = active[1] if active else name
    s = text(x, y, name, size, colour, anchor)
    if active:
        width = size*.67*len(name)
        left = x - {"start": 0, "middle": .5, "end": 1}[anchor]*width
        s += line(left, y-.9*size, left+width, y-.9*size, size*.08, colour)
    return s


def square(part, view, drawing):
    _, code = drawing_identity(part)
    if not re.fullmatch("[A-Z0-9]{6}", code):
        raise ValueError("Square needs the full six-character printable code")
    title = escape(f'{part["id"]} / {view}')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" '
            f'viewBox="0 0 600 600"><title>{title}</title>'
            + box(0, 0, 600, 600, "white") + drawing
            + text(300, 559, "oom.lt/"+code, 26, "#738087", mono=True, bold=False)
            + "</svg>\n")
