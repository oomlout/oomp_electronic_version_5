"""Read the *published* KiCad footprint, in front-view millimetres (+Y down).

This is a placement reference. No dimensions of the physical part are inferred
from the board lands, the courtyard or the silkscreen.
"""
from dataclasses import dataclass
from math import atan2, cos, dist, pi, radians, sin
import csv
from io import StringIO
from html import escape

from kicad_agents import kicad_sexpr as sx


@dataclass(frozen=True)
class Pad:
    number: str
    kind: str
    shape: str
    x: float
    y: float
    width: float
    height: float
    angle: float
    radius: float
    drill: tuple
    cuts: tuple
    primitives: tuple


def _primitives(node, w, h):
    """A custom copper pad is the union of its anchor and local primitives."""
    anchor = sx.value(sx.child(node, "options") or [], "anchor")
    shapes = (sx.child(node, "primitives") or [])[1:]
    if anchor not in ("rect", "circle") or not shapes:
        raise NotImplementedError("Unsupported pad shape or missing custom anchor")
    result = []
    for shape in shapes:
        kind = sx.tag(shape)
        stroke = float(sx.value(shape, "width", 0))
        filled = sx.value(shape, "fill") == "yes"
        if kind == "gr_circle" and (filled or stroke):
            centre = _point(shape, "center")
            result.append(("circle", centre, dist(centre, _point(shape, "end")), stroke, filled))
        elif kind in ("gr_poly", "gr_rect") and filled:
            if kind == "gr_rect":
                a, b = _point(shape, "start")
                c, d = _point(shape, "end")
                points = [(a,b), (c,b), (c,d), (a,d)]
            else:
                pts = sx.child(shape, "pts")[1:]
                if not all(sx.tag(p) == "xy" for p in pts):
                    raise NotImplementedError("Nonlinear custom pad polygon")
                points = [tuple(map(float, p[1:3])) for p in pts]
            result.append(("polygon", points, 0, stroke, True))
        else:
            raise NotImplementedError(f"Unsupported custom pad primitive {kind}")
    return min(w,h)/2 if anchor == "circle" else 0, tuple(result)


def _pad(node):
    at = sx.child(node, "at")
    x, y = map(float, at[1:3])
    w, h = map(float, sx.child(node, "size")[1:3])
    if node[3] not in ("roundrect", "circle", "oval", "rect", "custom"):
        raise NotImplementedError(f"Unsupported pad shape on {node[1]} ({node[3]})")
    ratio = float(sx.value(node, "roundrect_rratio", 0))
    radius = min(w, h) * (0.5 if node[3] in ("oval", "circle") else ratio)
    primitives = ()
    if node[3] == "custom":
        radius, primitives = _primitives(node, w, h)
    corners = (sx.child(node, "chamfer") or [])[1:]
    cuts = ()
    if corners:
        cut = min(w, h) * float(sx.value(node, "chamfer_ratio", 0))
        if not 0 < cut <= min(w, h)/2:
            raise NotImplementedError("Unsupported pad chamfer")
        cuts = tuple(cut if k in corners else 0 for k in
                     ("top_left", "top_right", "bottom_right", "bottom_left"))
    drill = sx.child(node, "drill")
    if drill and sx.child(drill, "offset"):
        raise NotImplementedError("Offset drill requires a dedicated drawing")
    hole = () if not drill else (tuple(map(float, drill[2:4])) if drill[1] == "oval"
                                  else (float(drill[1]),) * 2)
    return Pad(str(node[1]), node[2], node[3], x, y, w, h, -float(at[3]) if len(at) > 3 else 0,
               radius, hole, cuts, primitives)


def _pad_art(sheet, pad, scale):
    w, h = pad.width*scale, pad.height*scale
    if pad.cuts:
        # Walk clockwise, choosing an arc or straight cut at each corner.
        path = ""
        for i, (x, y) in enumerate(((-1,-1), (1,-1), (1,1), (-1,1))):
            r = (pad.cuts[i] or pad.radius)*scale
            a, b = (x*(w/2-r), y*h/2), (x*w/2, y*(h/2-r))
            if i % 2 == 0:
                a, b = b, a
            path += ("L" if path else "M") + "%g %g" % a
            path += ("L" if pad.cuts[i] or not r else f"A{r:g} {r:g} 0 0 1 ") + "%g %g" % b
        sheet.path(path+"Z", 0.23, fill="#d7dee1")
        return
    if not pad.primitives:
        sheet.rect(-w/2, -h/2, w, h, 0.23, "#d7dee1", pad.radius*scale)
        return
    # Paint all outlines, then all fills to hide internal union edges.
    for colour, extra in (("#000", 0.23), ("#d7dee1", 0)):
        sheet.rect(-w/2, -h/2, w, h, extra, colour, pad.radius*scale)
        for kind, pts, r, stroke, filled in pad.primitives:
            weight = stroke*scale+extra
            if kind == "circle":
                sheet.elements.append(
                    f'<circle cx="{pts[0]*scale:g}" cy="{pts[1]*scale:g}" r="{r*scale:g}" '
                    f'stroke="{colour}" stroke-width="{weight:g}" fill="{colour if filled else "none"}"/>')
            else:
                path = "M"+"L".join(f"{u*scale:g} {v*scale:g}" for u,v in pts)+"Z"
                sheet.elements.append(f'<path d="{path}" stroke-linejoin="round" fill="{colour}" '
                                      f'stroke="{colour}" stroke-width="{weight:g}"/>')


def _arc(a, b, c):
    """Sample a KiCad three-point arc in the direction containing its midpoint."""
    u, v = b[0]-a[0], b[1]-a[1]
    w, h = c[0]-a[0], c[1]-a[1]
    det = 2*(u*h-v*w)
    if abs(det) < 1e-10:
        return [a, b, c]
    x = a[0] + (h*(u*u+v*v)-v*(w*w+h*h))/det
    y = a[1] + (u*(w*w+h*h)-w*(u*u+v*v))/det
    r = dist((x, y), a)
    start, mid, end = [atan2(py-y, px-x) for px, py in (a, b, c)]
    span = (end-start) % (2*pi)
    if (mid-start) % (2*pi) > span:
        span -= 2*pi
    steps = max(4, int(abs(span)*20))
    return [(x+r*cos(start+i*span/steps), y+r*sin(start+i*span/steps)) for i in range(steps+1)]


def _point(node, name):
    return tuple(map(float, sx.child(node, name)[1:3]))


class LandPattern:
    def __init__(self, text):
        root = sx.parse(text)
        if sx.tag(root) != "footprint" or sx.value(root, "layer", "F.Cu") != "F.Cu":
            raise NotImplementedError("Expected front-side KiCad footprint")
        self.pads = [_pad(n) for n in sx.children(root, "pad")
                     if set(sx.child(n, "layers") or []) & {"F.Cu", "*.Cu"}]
        if not self.pads:
            raise NotImplementedError("No front copper or mounting holes")
        self.lines, self.circles = [], []
        for node in root:
            if not isinstance(node, list) or sx.value(node, "layer") != "F.Fab":
                continue
            kind = sx.tag(node)
            if kind == "fp_line":
                self.lines.append([_point(node, "start"), _point(node, "end")])
            elif kind == "fp_rect":
                x, y = _point(node, "start")
                u, v = _point(node, "end")
                self.lines.append([(x, y), (u, y), (u, v), (x, v), (x, y)])
            elif kind == "fp_poly":
                pts = [tuple(map(float, p[1:3])) for p in sx.children(sx.child(node, "pts"), "xy")]
                self.lines.append(pts + pts[:1])
            elif kind == "fp_circle":
                centre = _point(node, "center")
                self.circles.append((*centre, dist(centre, _point(node, "end"))))
            elif kind == "fp_arc":
                self.lines.append(_arc(*[_point(node, k) for k in ("start", "mid", "end")]))
            elif kind == "fp_curve":
                raise NotImplementedError("Curved Fab outline requires review")
        points = [p for line in self.lines for p in line]
        for x, y, r in self.circles:
            points.extend([(x-r, y-r), (x+r, y+r)])
        for pad in self.pads:
            a = radians(pad.angle)
            dx = (abs(cos(a))*pad.width + abs(sin(a))*pad.height)/2
            dy = (abs(sin(a))*pad.width + abs(cos(a))*pad.height)/2
            points.extend([(pad.x-dx, pad.y-dy), (pad.x+dx, pad.y+dy)])
            for kind, pts, r, stroke, _ in pad.primitives:
                extent = r + stroke/2
                for u, v in ([pts] if kind == "circle" else pts):
                    x = pad.x + u*cos(a) - v*sin(a)
                    y = pad.y + u*sin(a) + v*cos(a)
                    points.extend([(x-extent, y-extent), (x+extent, y+extent)])
        xs, ys = zip(*points)
        self.cx, self.cy = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
        self.width, self.height = max(xs)-min(xs), max(ys)-min(ys)

    @property
    def numbers(self):
        return {p.number for p in self.pads if p.number}

    def coordinates(self):
        """Keep repeated pad numbers and unnumbered mechanical holes."""
        stream = StringIO()
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["pad", "kind", "shape", "x_right_mm", "y_down_mm", "kicad_angle_deg",
                         "local_width_mm", "local_height_mm", "drill_width_mm", "drill_height_mm"])
        for p in self.pads:
            writer.writerow([p.number, p.kind, p.shape, p.x, p.y, -p.angle,
                             p.width, p.height, *(p.drill or ("", ""))])
        return stream.getvalue()

    def draw(self, sheet, cx, cy, scale, numbered=True):
        def xy(x, y):
            return cx+(x-self.cx)*scale, cy+(y-self.cy)*scale

        for line in self.lines:
            sheet.path("M" + "L".join("%g %g" % xy(*pt) for pt in line), 0.48)
        for x, y, r in self.circles:
            sheet.circle(*xy(x, y), r*scale, 0.45)
        for pad in self.pads:
            x, y = xy(pad.x, pad.y)
            sheet.elements.append(f'<g transform="translate({x:g} {y:g}) rotate({pad.angle:g})">')
            _pad_art(sheet, pad, scale)
            if pad.drill:
                u, v = (scale*d for d in pad.drill)
                sheet.rect(-u/2, -v/2, u, v, 0.22, "white", min(u, v)/2)
            sheet.elements.append("</g>")
        if numbered:
            for pad in self.pads:
                if not pad.number:
                    continue
                x, y = xy(pad.x, pad.y)
                size = min(4.8, min(pad.width, pad.height)*scale*0.94/max(1, len(pad.number)*0.64))
                sheet.elements.append(
                    f'<text x="{x:g}" y="{y+size*.34:g}" font-family="Consolas, monospace" '
                    f'font-weight="bold" text-anchor="middle" font-size="{size:g}" '
                    f'stroke="white" stroke-width="{size*.14:g}" paint-order="stroke">'
                    f'{escape(pad.number)}</text>')
