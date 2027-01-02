"""Draw the same measured profile in two paper layouts."""
from helper.dimension.a4 import fit_scale, ratio
from .model import fmt

# Paper weights and contrasting fills survive monochrome laser printing.
FILLS = {"body": "#fff", "metal": "#d2d9dc", "coating": "#525d64"}


def projection(sheet, profile, face, x, y, scale):
    h = profile.width if face == "plan" else profile.height
    items = [item for item in profile.features if item[0] == face]
    if not items:
        sheet.rect(x, y, profile.length*scale, h*scale, .35)
    for _, shape, style, u, v, *args in items:
        a, b = x+u*scale, y+v*scale
        w = .35 if style == "body" else .25
        fill = FILLS.get(style, "none")
        if shape == "line":
            c, d = x+args[0]*scale, y+args[1]*scale
            if style == "axis":
                sheet.axis(a, b, c, d)
            else:
                sheet.line(a, b, c, d, w, dash="2 1" if style == "hidden" else None)
        elif shape == "circle":
            sheet.circle(a, b, args[0]*scale, w, fill)
        elif style == "hidden":
            sheet.path(f"M{a:g} {b:g}h{args[0]*scale:g}v{args[1]*scale:g}h{-args[0]*scale:g}Z",
                       .18, dash="2 1")
        else:
            sheet.rect(a, b, args[0]*scale, args[1]*scale, w, fill)


def draw(s, p, cx, cy, available_w, available_h):
    """Fit a dimensioned plan and aligned elevation after reserving arrow lanes."""
    gap = 22 if p.height else 0
    depth = p.width + (p.height or 0)
    k = fit_scale(p.length, depth, available_w, available_h-gap-(13 if p.span else 0))
    l, w = p.length*k, p.width*k
    x, y = cx-l/2, cy-(depth*k+gap)/2 + (6 if p.span else 0)
    right, bottom = x+l, y+w
    projection(s, p, "plan", x, y, k)
    rule = p.sources.get("series", {})
    if rule.get("marking"):
        mark = rule["marking"]
        size = min(10, w*.42, l*.48/len(mark))
        color = "#fff" if "top_end" in rule["measurements"] else "#000"
        s.text(cx, y+w/2+.32*size, mark, size, anchor="middle", bold=True, mono=True, colour=color)
        if rule.get("overbar"):
            s.line(cx-.6*size, y+w/2-.52*size, cx+.6*size, y+w/2-.52*size, .55)
    # Outer witnesses first so a short inner label can interrupt them.
    s.horizontal(x, right, y, y-(21 if p.span else 9), p.labels.get("length", fmt(p.length)))
    if p.span:
        a, b, label = p.span
        s.horizontal(x+a*k, x+b*k, y, y-9, label)
    s.vertical(y, bottom, right, right+10, p.labels.get("width", fmt(p.width)))
    def caption(label, baseline):
        # Clear the rotated width and height tolerances on narrow outlines.
        left = min(x, right+4-1.8*len(label))
        s.text(left, baseline, label.upper(), 3, mono=True, bold=True)
    caption(p.plan, bottom+7.5)
    if p.height:
        top = bottom+gap
        projection(s, p, "side", x, top, k)
        s.vertical(top, top+p.height*k, right, right+10, p.labels.get("height", fmt(p.height)))
        if rule.get("measurements", {}).get("bottom_end"):
            end = rule["measurements"]["bottom_end"]["nom"]
            base = top+p.height*k
            s.horizontal(x, x+k*end, base, base+10, fmt(end))
            s.text(right, base+8, "UNDERSIDE", 3, mono=True, bold=True, anchor="end")
        else:
            caption(p.side, top+p.height*k+7.5)
    return ratio(k)


def table(s, p, x, y, width, *, limit=5):
    if len(p.rows) > limit:
        raise ValueError("Move excess dimensions to a separate detail")
    for i, (name, value) in enumerate(p.rows[:limit]):
        baseline = y + i*7.5
        # Reserve each field's actual monospace width, including tolerance limits.
        size = min(3.35, (width-3)/(.62*(len(str(name))+len(str(value)))))
        if size < 2.5:
            raise ValueError(f"Shorten measurement name or split row: {name} / {value}")
        s.text(x, baseline, name, size, mono=True)
        s.text(x+width, baseline, value, size, mono=True, anchor="end", bold=True)
        s.line(x, baseline+2, x+width, baseline+2, .14, "#9aa5aa")
