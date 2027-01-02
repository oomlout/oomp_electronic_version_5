"""Verified mechanical connector views. Never substitute pads for terminals.

The pitch axes describe positions only. Unspecified openings, latches, bevels,
and contact widths are omitted. Each rule is limited to the cited order table.
"""
from math import isclose
import re

from .model import Profile, fmt, positive


def _matches(fields, **values):
    return isinstance(fields, dict) and all(
        positive(fields.get(key)) and isclose(fields[key], expected)
        for key, expected in values.items()
    )


def _positions(p, n, pitch, margin=None, tolerance=""):
    span = round((n-1)*pitch, 6)
    x0 = (p.length-span)/2 if margin is None else margin
    if n > 1:
        p.span = x0, x0+span, fmt(span)+tolerance
    return [x0 + i*pitch for i in range(n)]


def _headers(part, d, maker, order, t):
    """Plan looking down the posts. Front elevation includes both free ends."""
    if (maker == "Samtec" and order == "FTSH-105-01-L-D" and
            t[:5] == ("header", "1_27_mm_pitch", "through_hole", "dual_row", "10_pin")):
        if not _matches(d, length=6.35, width=3.43, pitch=1.27, row_spacing=1.27,
                        post_length=3.05, tail_length=2.30, body_height=2.51, contact_width=.406):
            return
        n, pitch, pin = 5, d["pitch"], d["contact_width"]
        body, post, tail = d["body_height"], d["post_length"], d["tail_length"]
        p = Profile("Dual row header", d["length"], d["width"], round(post+body+tail, 4),
                    "Samtec FTSH-1XX rev BY p.1 fig.1", "Unkeyed. Two rows coincide in elevation.",
                    labels={"length": "6.35 +0.13/-0.25"})
        positions = _positions(p, n, pitch)
        rows = [(p.width+sign*d["row_spacing"])/2 for sign in (-1, 1)]
        p.rows = [("Pitch X / Y", "1.27 / 1.27"), ("Pin SQ", "0.406 REF"),
                  ("Insulator", "2.51"), ("Post", "3.05"), ("Tail", "2.30")]
    elif (not maker and not order and t[:3] == ("header_long", "2_54_mm_pitch", "through_hole")
          and re.fullmatch(r"([1-9]|[1-3][0-9]|40)_pin", t[3])):
        ref = part.get("dimension_reference") or {}
        if not isinstance(ref, dict) or not str(ref.get("drawing")).startswith("HYC-1812011115,"):
            return
        h = part.get("header_dimensions_mm")
        n = int(t[3].split("_")[0])
        if not (_matches(h, pitch=2.54, pin_square=.64, insulator_height=2.50,
                         insulator_depth=2.50, front_pin=6.25, rear_pin=6.25, overall_pin=15)
                and _matches(d, length=2.54*n, width=15, height=2.5)):
            return
        pitch, pin = h["pitch"], h["pin_square"]
        body, post, tail = h["insulator_height"], h["front_pin"], h["rear_pin"]
        p = Profile("Long single row header", d["length"], h["insulator_depth"], h["overall_pin"],
                    "HOAUC HYC-1812011115 p.1, A/B table",
                    "Family reference. Mould relief and tip bevels omitted.",
                    labels={"length": fmt(d["length"])+" ±0.30", "width": "2.50 ±0.15"})
        positions = _positions(p, n, pitch, tolerance=" ±0.10")
        rows = [p.width/2]
        p.rows = [("Pin count", str(n)), ("Pitch", "2.54 ±0.10"), ("Pin SQ", "0.64"),
                  ("Insulator", "2.50 ±0.15"), ("Each end", "6.25 ±0.25")]
    else:
        return
    p.plan, p.side = "Post face", "Post / insulator / tail"
    p.rect(0, 0, p.length, p.width)
    for y in rows:
        p.line(0, y, p.length, y, style="axis")
    p.rect(0, post, p.length, body, face="side")
    for x in positions:
        for y in rows:
            p.rect(x-pin/2, y-pin/2, pin, pin, style="metal")
        p.rect(x-pin/2, 0, pin, post, face="side", style="metal")
        p.rect(x-pin/2, post+body, pin, tail, face="side", style="metal")
    return p


def _axis_views(p, n, pitch):
    """A table gives pitch and envelope, but no cavity section dimensions."""
    positions = _positions(p, n, pitch)
    for face, depth in (("plan", p.width), ("side", p.height)):
        p.rect(0, 0, p.length, depth, face=face)
        for x in positions:
            p.line(x, 0, x, depth, style="axis", face=face)
    return p


def _fab(part, prefix):
    doc = part.get("dimension_reference")
    return isinstance(doc, dict) and str(doc.get("document")).startswith(
        f"KiCad Connector_JST JST_{prefix}_")


def _jst_extended(part, d, order, t):
    """Additional header tables. The PH side entry includes a reference toe."""
    ph = re.fullmatch(r"([BS])([2-9]|1[0-6])B-PH-SM4-TB", order)
    sh = re.fullmatch(r"([BS])M(0[2-9]|1[0-6]|20)B-SRSS-TB", order)
    xh = re.fullmatch(r"([BS])([2-9]|1[0-6]|20)B-XH-A", order)
    match = ph or sh or xh
    if not match or t[4]:
        # SH page 3 specifies natural ivory. A separate black variant
        # sharing the same order string needs its own supporting evidence.
        return
    top, n = match[1] == "B", int(match[2])
    direction = "surface_mount_vertical" if top else "surface_mount_right_angle"
    labels, extra = {}, []
    if ph:
        if not top and n == 16:
            return
        series, token, pitch = "PH", "2_mm_pitch", 2
        depth, height, allowance = (5, 6.6, 5.95) if top else (8.6, 5.5, 5.9)
        ref = "JST PH p.4 SMT A/B table"
        # The side view gives 6.00 to the upper shoulder, then 2.60
        # reference to the toe. Its lower ledge is not fully specified.
        extra = [("Tail", "2.00 REF" if top else "2.60 REF")]
        if not top:
            labels["width"] = "8.60 REF"
            extra.append(("Shoulder", "6.00"))
    elif sh:
        if (top and n == 20) or (not top and n == 16):
            return
        series, token, pitch = "SH", "1_mm_pitch", 1
        depth, height, allowance = (2.9, 4.25, 3) if top else (4.25, 2.9, 3)
        ref = "JST SH p.3 header A/B table"
        extra = [("Tail", "0.70"), ("Foot offset", "0.05")]
    else:
        if not top and n == 20:
            return
        series, token, pitch = "XH", "2_5_mm_pitch", 2.5
        direction = "through_hole" if top else "through_hole_right_angle"
        depth, height, allowance = (5.75, 7, 4.9) if top else (11.50, 6.10, 4.9)
        ref = "JST XH p.5 header A/B table"
        extra = [("Post SQ", "0.64"), ("Tail", "3.40 REF")]
        if not top:
            labels["height"] = "6.10 REF"
    length = round((n-1)*pitch+allowance, 6)
    if t[:4] != ("jst_"+series.lower(), token, direction, f"{n}_pin"):
        return
    fab = ph and not top and _fab(part, "PH_"+order) and _matches(d, width=7.60)
    if not (_matches(d, length=length) and (fab or _matches(d, width=depth))):
        return
    if "height" in d and not _matches(d, height=height):
        return
    shoulder = bool(ph) and not top
    p = Profile(series+(" top entry" if top else " side entry"), length, depth, height, ref,
                "Depth includes tail. Dashed zone beyond shoulder." if shoulder else
                "Body limits and contact axes. Tail omitted.",
                labels=labels, plan="Mating face" if top else "Plan",
                side="Body elevation" if top else "Mating face",
                rows=[("Circuits", str(n)), ("Pitch", fmt(pitch)),
                      ("End to axis", fmt(allowance/2))]+extra)
    if shoulder:
        # Top housing ends 6 mm behind the mouth. Draw the extent to the
        # tail separately, without guessing the lower ledge or tail width.
        p.rect(0, 0, length, 2.6, style="hidden")
        p.rect(0, 2.6, length, 6)
        p.rect(0, 0, length, height, face="side")
        for x in _positions(p, n, pitch):
            p.line(x, 0, x, depth, style="axis")
            p.line(x, 0, x, height, face="side", style="axis")
        return p
    _axis_views(p, n, pitch)
    if xh:
        # Reference post location from the front edge. No boss on the -A.
        p.rows[2] = ("Row to front", "2.35 REF" if top else "9.20")
        y = depth-(2.35 if top else 9.2)
        p.line(0, y, length, y, style="axis")
        for x in _positions(p, n, pitch):
            p.rect(x-.32, y-.32, .64, .64, style="metal" if top else "hidden")
    return p


def _jst(part, d, maker, order, t):
    # JST PH p.3 table A/B. BnB top entry and SnB side entry differ in
    # BOTH depth and height. The SM4-TB series has a separate order table.
    match = re.fullmatch(r"([BS])([2-9]|1[0-6])B-PH-K-S", order)
    if maker != "JST":
        return
    if not match:
        return _jst_extended(part, d, order, t)
    if t[:2] != ("jst_ph", "2_mm_pitch") or t[4]:
        return
    top, n = match[1] == "B", int(match[2])
    direction = "through_hole_vertical" if top else "through_hole_right_angle"
    if t[2:4] != (direction, f"{n}_pin"):
        return
    length, depth, height = (n-1)*2+3.9, 4.5 if top else 7.6, 6 if top else 4.8
    # Legacy top entry KiCad F.Fab extends by 0.41 in both axes. Tolerate
    # that one documented alternative. Draw exclusively from JST dimensions.
    if not (_matches(d, length=length, width=depth) or (
            top and _fab(part, "PH_"+order[:-2])
            and _matches(d, length=length+.41, width=depth+.41))):
        return
    if "height" in d and not _matches(d, height=height):
        return
    p = Profile("PH top entry" if top else "PH side entry", length, depth, height,
                "JST PH p.3 through-hole A/B table",
                "Body and post axes only. Tail projects below seat.",
                rows=[("Circuits", str(n)), ("Pitch", "2.00"), ("End to axis", "1.95"),
                      ("Tail", "3.40 REF")],
                plan="Mating face" if top else "Plan",
                side="Body elevation" if top else "Mating face")
    return _axis_views(p, n, 2)


def _blocks(part, d, maker, order, t):
    if t[:3] != ("terminal_block", "3_5_mm_pitch", "through_hole"):
        return
    # 4UCON drawings 19710–19718 have identical geometry and a variable
    # number of contacts. Smaller codes need independent source review.
    te = maker == "TE Connectivity" and order == "1776275-2"
    if te:
        n, lock, depth, body, tail, row = 2, .5, 7, 8.3, 4.2, 3.4
        ref = "Tyco BUCHANAN 1308389 (6-07) p.96"
        if not _matches(d, length=7, width=depth, height=body):
            return
    elif maker == "4UCON Technology" and re.fullmatch(r"1971[0-8]", order):
        n, lock, depth, body, tail, row = int(order)-19694, .4, 7.4, 8.6, 3.5, 3.9
        ref = f"4UCON {order} rev B0 p.1"
        if not _matches(d, length=n*3.5+lock, width=depth, height=body):
            return
    else:
        return
    c = part.get("connector_dimensions_mm")
    if t[3] != f"{n}_pin" or not _matches(c, pitch=3.5, positions=n):
        return
    # Both products are shown viewing wire entry, with the extra interlock
    # at left. Distinguish total length from the modular base (pitch x N).
    p = Profile("Side entry terminal block", n*3.5+lock, depth, round(body+tail, 4), ref,
                "Left interlock included. Round wire entries." if te else
                "Left interlock included. Wire entry height unspecified.",
                plan="Screw axes / tail row", side="Wire side",
                rows=[("Pitch", "3.50"), ("Left lock", fmt(lock)), ("Body", fmt(body)),
                      ("Tail", fmt(tail)), ("Wire entry", "Ø2.00" if te else "1.60 SQ")])
    p.rect(0, 0, p.length, p.width)
    p.rect(0, 0, p.length, body, face="side")
    p.line(lock, 0, lock, depth)
    p.line(lock, 0, lock, body, face="side")
    p.line(lock, row, p.length, row, style="axis")
    for x in _positions(p, n, 3.5, margin=lock+1.75):
        p.line(x, 0, x, depth, style="axis")
        p.rect(x-.45, body, .90, tail, face="side", style="metal")
        if te:
            p.circle(x, body-2.10, 1, face="side")
        else:
            p.rect(x-.45, row-.25, .90, .50, style="hidden")
        p.line(x, 0, x, body, face="side", style="axis")
    return p


def _jst_housing(d, order, t):
    """The A dimension counts active contacts, including plugged variants."""
    ph = re.fullmatch(r"PHR-([2-9]|1[0-6])", order)
    gh = re.fullmatch(r"GHR-(0[2-9]|1[0-5])V-S", order)
    sh = re.fullmatch(r"SHR-(0[2-9]|1[0-6]|20)V-S(-B)?", order)
    xh = re.fullmatch(r"XHP-([1-9]|1[0-6]|20)", order)
    plugged = {"XHP-2(10.0)-U": (2, 10), "XHP-6(5.0)-U": (6, 5)}
    suffix, extra = "", []
    note = "Cavity axes only. Retention profile omitted."
    if ph:
        series, page, pitch, n = "PH", 3, 2, int(ph[1])
        delta, w, h = 3.8, 6.85, 4.50
    elif gh:
        series, page, pitch, n = "GH", 3, 1.25, int(gh[1])
        delta, w, h = 2.50, 5.70, 4.15
    elif sh:
        series, page, pitch, n = "SH", 2, 1, int(sh[1])
        if not sh[2] and n > 15:
            return
        suffix = "with_protrusions" if sh[2] else "without_protrusions"
        delta, w, h = 4 if sh[2] else 2, 5, 2.80
        extra = [("Protrusions", "Yes" if sh[2] else "No")]
        if sh[2]:
            note = "Envelope includes protrusions. Shape omitted."
    elif xh or order in plugged:
        series, page = "XH", 4
        if xh:
            n, pitch = int(xh[1]), 2.5
        else:
            n, pitch = plugged[order]
            suffix = "plugged_cavities"
            note = "Active axes only. Plugged cavities omitted."
        delta, w, h = 4.8, 7.50+.25, 5.70
        extra = [("Body", "7.50"), ("Projection", "0.25")]
    else:
        return
    token = f"{pitch:g}".replace(".", "_")+"_mm_pitch"
    if t[:6] != ("jst_"+series.lower(), token, "housing", f"{n}_pin", "white", suffix):
        return
    if not _matches(d, length=(n-1)*pitch+delta, width=w, height=h):
        return
    p = Profile(series+" crimp housing", d["length"], w, h,
                f"JST {series} p.{page} housing A/B table", note,
                rows=[("Circuits", str(n)), ("Pitch", fmt(pitch) if n > 1 else "N/A"),
                      ("End to axis", fmt(delta/2))]+extra, side="Mating face")
    _axis_views(p, n, pitch)
    if series == "XH":
        p.line(0, 7.50, p.length, 7.50)
    return p


def _accessories(part, d, maker, order, t):
    if maker == "JST" and t[2] == "housing":
        return _jst_housing(d, order, t)
    if maker != "Harwin" or t[:2] != ("header", "2_54_mm_pitch"):
        return
    if t[2] == "housing":
        # M20-106 issue 8 explicitly removes position count 11.
        match = re.fullmatch(r"M20-106(0[1-9]|10|12)00", order)
        if not match:
            return
        n = int(match[1])
        if t[3] != f"{n}_pin" or not _matches(d, length=n*2.54+.2, width=14, height=2.5):
            return
        p = Profile("Single row crimp housing", d["length"], 14, 2.5,
                    "Harwin M20-106XX00 issue 8 sheet 2",
                    "Cavity centre lines. No contact or latch dimensions.",
                    rows=[("Contacts", str(n)), ("Pitch", "2.54 TYP"), ("End to axis", "1.37"),
                          ("Mating pin", "5.50–6.30")],
                    labels={"length": fmt(d["length"])+" ±0.30"}, side="Mating face")
        return _axis_views(p, n, 2.54)
    if (t[2:6] != ("crimp", "1_pin", "socket", "22_to_30_awg") or
            (order, t[6]) not in {("M20-1180042", "gold"), ("M20-1180046", "tin")} or
            not _matches(d, length=11.7, width=2.3, height=2.6)):
        return
    p = Profile("Loose female crimp", 11.7, 2.3, 2.6,
                "Harwin M20-11800XX issue 13 sheet 2",
                "End sections only. Dashed limits at nominal length.",
                rows=[("Socket Z", "1.65 × 1.50"), ("Wire Y", "1.70 × 1.70"),
                      ("Sleeve X", "2.30 × 2.60"), ("Wing length", "1.70"),
                      ("Full span", "12.04 REF")],
                plan="End envelopes", side="Socket / insulation", span=(0, 4.5, "4.50"))
    # Sections Z and X share the lower datum in elevation. Do not invent
    # a longitudinal placement for section Y or interpolate any shoulders.
    for face, depth, small, y in (("plan", 2.3, 1.65, (2.3-1.65)/2),
                                  ("side", 2.6, 1.5, 2.6-1.5)):
        p.rect(0, 0, p.length, depth, face=face, style="hidden")
        p.rect(0, y, 4.5, small, face=face, style="metal")
        p.rect(p.length-1.7, 0, 1.7, depth, face=face, style="metal")
    p.line(0, p.width/2, p.length, p.width/2, style="axis")
    return p


def _interfaces(part, d, maker, order, t):
    if (maker == "Same Sky" and order == "PJ-102A" and
            t[:3] == ("dc_power_jack", "through_hole", "right_angle")):
        if not _matches(d, body_width=9, body_height=11, length=14.4, axis_height=6.5,
                        opening_diameter=6.4, centre_pin_diameter=2, insertion_depth=9.5):
            return
        # Rotate the body relative to the catalogue L/W to show the socket
        # face directly below the plan. Width including tabs is 9.35.
        p = Profile("Right angle DC jack", d["body_width"], d["length"], d["body_height"],
                    "Same Sky PJ-102A 03/11/25 p.2",
                    "Body only. Terminal tabs excluded from both views.",
                    rows=[("Bore", "Ø6.40"), ("Centre pin", "Ø2.00"), ("Nose", "3.50"),
                          ("Axis height", "6.50 ±0.10"), ("Insertion", "9.50")],
                    side="Mating face")
        x, y = p.length/2, p.height-d["axis_height"]
        p.rect(0, 0, p.length, p.width)
        p.line(0, p.width-3.5, p.length, p.width-3.5)
        p.line(x, 0, x, p.width, style="axis")
        p.rect(0, 0, p.length, p.height, face="side")
        p.circle(x, y, d["opening_diameter"]/2, face="side")
        p.circle(x, y, d["centre_pin_diameter"]/2, face="side", style="metal")
        p.line(x, 0, x, p.height, face="side", style="axis")
        p.line(0, y, p.length, y, face="side", style="axis")
        return p
    if (maker == "Molex" and order == "200528-0150" and
            t == ("fpc", "1_mm_pitch", "surface_mount", "15_pin", "right_angle",
                  "bottom_contact", "flip_lock")):
        if not _matches(d, housing_width=20.2, housing_depth=3.95, contact_pitch=1,
                        contact_span=14, height=1.9, open_height=4.06, actuator_width=18.6):
            return
        # Reference depth 5.25 excludes tails (5.30). A excludes fitting nails.
        p = Profile("FPC flip lock", d["housing_width"], 5.25, d["height"],
                    "Molex 2005281000-SD rev C sheet 2 (PDF p.5)",
                    "Closed. Fitting nails and terminals excluded.",
                    rows=[("Pitch", "1.00"), ("Housing depth", "3.95"),
                          ("Actuator", "18.60 ±0.20"), ("Open height", "4.06 REF"),
                          ("Insertion", "4.00 REF")],
                    labels={"length": "20.20 ±0.20", "width": "5.25 REF",
                            "height": "1.90 +0/-0.20"}, side="Contact axes")
        depth, actuator = d["housing_depth"], d["actuator_width"]
        p.rect(0, 0, p.length, depth)
        p.rect((p.length-actuator)/2, depth, actuator, p.width-depth, style="metal")
        p.rect(0, 0, p.length, p.height, face="side")
        for x in _positions(p, 15, 1, tolerance=" REF"):
            p.line(x, 0, x, depth, style="axis")
            p.line(x, 0, x, p.height, face="side", style="axis")
        return p


def build(group, part, d):
    if (part.get("taxonomy_2") != "connector" or part.get("diagram_geometry_unverified")
            or not d):
        return
    rule = {6: _headers, 8: _jst, 9: _blocks, 19: _accessories, 21: _interfaces}.get(group)
    if rule:
        taxonomy = tuple(str(part.get(f"taxonomy_{i}") or "") for i in range(3, 10))
        return rule(part, d, part.get("manufacturer"), str(part.get("part_number_manufacturer") or ""),
                    taxonomy)
