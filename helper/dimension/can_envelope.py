"""Cylindrical SMT capacitors with a rectangular base and opposed terminals."""
from helper.dimension.a4 import DETAIL, fit_scale, ratio


def supported(part, d):
    return (part.get("taxonomy_2") == "capacitor"
            and {"diameter", "base_length", "base_width", "height",
                 "terminal_span_max", "lead_width"} <= d.keys()
            and d["terminal_span_max"] > d["base_length"] >= d["diameter"]
            and d["base_width"] >= d["diameter"] > d["lead_width"])


def draw(s, part, d, cx, cy, max_w, max_h):
    """Plan and simplified seated profile. No assumed base thickness."""
    scale = fit_scale(d["terminal_span_max"], d["base_width"] + d["height"],
                      max_w, max_h - 20)
    radius = scale * d["diameter"] / 2
    half_base = scale * d["base_length"] / 2
    half_span = scale * d["terminal_span_max"] / 2
    lead = scale * d["lead_width"]
    depth = scale * d["base_width"]
    height = scale * d["height"]
    top = cy - (depth + height + 20) / 2
    middle, bottom = top + depth / 2, top + depth
    left, right = cx - half_base, cx + half_base
    s.rect(left, top, 2 * half_base, depth)
    s.circle(cx, middle, radius)
    s.cross(cx, middle, radius + 2)
    for x in (cx - half_span, right):
        s.rect(x, middle - lead / 2, half_span - half_base, lead, DETAIL)
    pins = {str(p.get("number")): p.get("name") for p in (part.get("pins") or {}).values()}
    if pins == {"1": "+", "2": "-"}:
        # Conventional plan orientation. Do not infer polarity from the land sizes.
        for sign, symbol in ((-1, "+"), (1, "−")):
            s.text(cx + sign * radius * .45, middle - radius * .19, symbol,
                   min(4.5, radius * .42), bold=True, anchor="middle")
    s.horizontal(left, right, top, top - 9, f'{d["base_length"]:.2f}')
    s.vertical(top, bottom, right, cx + half_span + 10, f'{d["base_width"]:.2f}')
    s.horizontal(cx - half_span, cx + half_span, middle + lead / 2, bottom + 9,
                 f'{d["terminal_span_max"]:.2f} MAX')

    y = bottom + 20
    s.rect(cx - radius, y, 2 * radius, height)
    s.axis(cx, y - 3, cx, y + height + 3)
    s.line(left - 3, y + height, right + 3, y + height, DETAIL)
    s.vertical(y, y + height, right + 3, cx + half_span + 10, f'{d["height"]:.2f}',
               other=right + 3)
    s.horizontal(cx - radius, cx + radius, y + height, y + height + 9,
                 f'Ø{d["diameter"]:.2f}')
    return ratio(scale)
