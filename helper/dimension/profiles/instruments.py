"""Verified outlines for resonators, controls, modules, power and hardware.

Gate each design on the reviewed order AND the measured fields used below.
Never substitute display extents, host PCB holes or copper for these dimensions.
Drawing references use PDF page numbers, except ANO (saved vendor JPEG).
"""
from .model import Profile, fmt


def _resonator(d):
    length, width, h = d["length"], d["width"], d["height"]
    pitch, terminal = d["terminal_pitch"], d["terminal_width"]
    p = Profile("Ceramic resonator", length, width, h,
                "Murata CSTCE12M0G52-R0 p.1",
                "Centre terminal 2 is ground. Underside shown.",
                plan="Underside 3  2  1", side="Envelope")
    p.rect(0, 0, length, width)
    for i in (-1, 0, 1):
        x = length/2 + pitch*i
        p.rect(x-terminal/2, 0, terminal, width, style="metal")
        p.line(x, 0, x, width, style="axis")
    p.span = length/2-pitch, length/2, fmt(pitch)
    p.rows = [("Length", "3.20 ±0.15"), ("Width", "1.30 ±0.15"),
              ("Height", "0.70 ±0.10"), ("Terminal", "0.40 ±0.10"),
              ("Pitch", "1.20 ±0.10")]
    return p


def _watch(d):
    diameter, length = d["diameter_max"], d["body_length_max"]
    pitch, lead = d["lead_pitch"], d["lead_length_min"]
    wire = d["wire_diameter"]
    p = Profile("Cylindrical watch crystal", diameter, diameter, length + lead,
                "Abracon AB26T 06.29.10 p.1",
                "Body max and lead min shown. No overall limit.",
                plan="Lead end", side="Straight leads")
    p.labels = {"height": "6.2 MAX + 6 MIN", "length": "Ø2.10 MAX", "width": "Ø2.10 MAX"}
    p.circle(diameter/2, diameter/2, diameter/2)
    p.rect(0, 0, diameter, length, face="side")
    p.line(0, diameter/2, diameter, diameter/2, style="axis")
    p.line(diameter/2, 0, diameter/2, diameter, style="axis")
    for x in ((diameter-pitch)/2, (diameter+pitch)/2):
        p.circle(x, diameter/2, wire/2, style="metal")
        p.rect(x-wire/2, length, wire, lead, face="side", style="metal")
    p.span = (diameter-pitch)/2, (diameter+pitch)/2, fmt(pitch)
    p.rows = [("Can", "Ø2.10 MAX"), ("Can length", "6.20 MAX"),
              ("Lead", "6.00 MIN"), ("Wire", "Ø0.26"), ("Pitch", "0.80")]
    return p


def _shaft(d):
    length, width, h = d["body_length"], d["body_width"], d["body_height"]
    shaft, bush, flat = d["shaft_length"], d["bushing_length"], d["flat_length"]
    r = d["shaft_diameter"]/2
    cx, cy = length/2, width/2
    p = Profile("Push encoder / F shaft", length, width, h + shaft,
                "Bourns PEC11R-4215F-S0024 p.2",
                "Body and shaft only. Flat rotated into view.",
                plan="Shaft end", side="Above seat")
    p.rect(0, 0, length, width)
    p.circle(cx, cy, 3.5)
    # The F end has a 4.50 mm across-flat distance on a 6 mm shaft.
    # Draw the circular shoulder and project the chord onto the elevation.
    p.circle(cx, cy, r, style="metal")
    chord_x = cx-r+4.5
    half = (r*r-(chord_x-cx)**2)**.5
    p.line(chord_x, cy-half, chord_x, cy+half, style="body")
    p.line(cx-r, cy, cx+r, cy, style="axis")
    p.line(cx, cy-r, cx, cy+r, style="axis")
    p.rect(0, shaft, length, h, face="side")
    p.rect(cx-3.5, shaft-bush, 7, bush, face="side", style="metal")
    for a, b in zip([(cx-r, 0), (chord_x, 0), (chord_x, flat), (cx+r, flat), (cx+r, shaft-bush)],
                    [(chord_x, 0), (chord_x, flat), (cx+r, flat), (cx+r, shaft-bush), (cx-r, shaft-bush)]):
        p.line(*a, *b, face="side", style="body")
    p.line(cx-r, shaft-bush, cx-r, 0, face="side", style="body")
    p.span = cx-r, cx+r, "Ø6.00"
    p.rows = [("Body", "6.50"), ("Shaft L", "15.00"), ("Bushing", "M7 × 0.75"),
              ("LB / F", "5.00 / 7.00"), ("Flat", "4.50 ±0.05")]
    return p


def _wheel(d):
    dia = d["length"]
    p = Profile("ANO navigation wheel", dia, dia, d["body_height"],
                "Adafruit 5001 ANO Encoder drawing",
                "Body only. Check ninth hole before PCB layout.",
                plan="Wheel face", side="Envelope")
    for key in ("length", "bezel_diameter", "scroll_wheel_diameter", "button_diameter"):
        p.circle(dia/2, dia/2, d[key]/2)
    p.line(0, dia/2, dia, dia/2, style="axis")
    p.line(dia/2, 0, dia/2, dia, style="axis")
    p.labels = {"length": "Ø34.40", "width": "Ø34.40"}
    p.rows = [("Ring", "Ø32.00"), ("Wheel", "Ø22.90"), ("Centre", "Ø8.10"),
              ("Pin length", "3.50"), ("General", "±0.40")]
    return p


def _matrix(d):
    length, width = d["length"], d["width"]
    height = d["body_height"]
    pitch, dots = d["pixel_pitch"], d["dot_diameter"]
    lead, tail = d["lead_diameter"], d["lead_length_below_seat"]
    p = Profile("8 × 8 LED matrix", length, width, height + tail,
                "BetLux BL-M15B883UHR-11 v3 p.3",
                "Pin 1 lower left. Two rows of eight leads.",
                plan="Emitting face", side="Seat envelope")
    p.rect(0, 0, length, width)
    p.rect(0, 0, length, height, face="side")
    for col in range(8):
        x = length/2 + (col-3.5)*pitch
        for row in range(8):
            p.circle(x, width/2 + (row-3.5)*pitch, dots/2, style="detail")
        u = length/2 + (col-3.5)*d["lead_pitch"]
        p.rect(u-lead/2, height, lead, tail, face="side", style="metal")
    p.span = length/2-3.5*pitch, length/2+3.5*pitch, "7 × 4.70"
    p.rows = [("Dot", "Ø3.70"), ("Seat", "10.30"), ("Lead", "Ø0.51"),
              ("Pitch / rows", "2.54 / 28.20"), ("Tail", "4.50 ±0.50")]
    return p


def _pico(d):
    length, width, thickness = d["length"], d["board_length"], d["board_thickness"]
    mx, my = d["mounting_spacing_x"], d["mounting_spacing_y"]
    xs, ys = [(length-mx)/2, (length+mx)/2], [(width-my)/2, (width+my)/2]
    p = Profile("Pico W board outline", length, width, thickness,
                "Raspberry Pi Pico W pp.7,12 figs.3,7",
                "USB at top. Origin upper left. +X right, +Y down.",
                plan="Top / ABS XY", side="PCB only")
    p.rect(0, 0, length, width)
    for x in xs:
        for y in ys:
            r = d["mounting_hole_diameter"]/2
            p.circle(x, y, r)
            p.line(x-r, y, x+r, y, style="axis")
            p.line(x, y-r, x, y+r, style="axis")
    for x in ((length-d["row_spacing"])/2, (length+d["row_spacing"])/2):
        for n in range(20):
            p.circle(x, width/2 + (n-9.5)*d["pitch"], .5, style="detail")
    aw, ah = d["antenna_keepout_width"], d["antenna_keepout_length"]
    p.rect((length-aw)/2, width-ah, aw, ah, style="hidden")
    p.span = *xs, fmt(mx)
    p.rows = [("4 holes", "Ø2.10 ±0.05"), ("X at both Y", " / ".join(map(fmt, xs))),
              ("Y at both X", " / ".join(map(fmt, ys))), ("Antenna clear", "14 × 9"),
              ("USB beyond", "1.30 TYP")]
    return p


def _fuse(d):
    # No nominal wire spacing is specified. Keep the as-supplied body box
    # independent of the 5.08 mm hole centres chosen for the host footprint.
    p = Profile("Radial resettable fuse", d["maximum_body_width"], d["maximum_thickness"],
                d["maximum_seated_height"], "Littelfuse RXEF025 pp.4–5 figs.2,4,5",
                "Maximum envelope above seat. Free leads omitted.",
                plan="Envelope", side="Above seat")
    p.labels = {k: fmt(getattr(p, k))+" MAX" for k in ("length", "width", "height")}
    p.rows = [("Pitch C", "4.30–5.80"), ("Wire", "Ø0.51"), ("Free D", "7.60 MIN"),
              ("Offset H", "1.17 TYP")]
    return p


def _choke(d):
    length, width = d["length"], d["width"]
    depth, terminal = d["terminal_depth"], d["terminal_width"]
    p = Profile("Shielded power inductor", length, width, d["maximum_height"],
                "TDK VLS5045EX-1R0N 20230111 p.4",
                "Part electrodes only. Gap is a reference dimension.",
                plan="Underside", side="Envelope")
    p.rect(0, 0, length, width)
    for x in (0, length-depth):
        p.rect(x, (width-terminal)/2, depth, terminal, style="metal")
    p.span = depth, length-depth, "2.40 REF"
    p.labels["height"] = "4.50 MAX"
    p.rows = [("Body L, W", "5.00 ±0.30"), ("Height", "4.50 MAX"),
              ("End depth", "1.30 ±0.20"), ("End width", "3.90 ±0.20")]
    return p


def _buzzer(d):
    dia, height = d["length"], d["body_height"]
    wire, tail = d["lead_diameter"], d["lead_length"]
    p = Profile("Magnetic buzzer", dia, dia, height + tail,
                "CUI CEM-1203(42) 2006 p.2",
                "Port facing up. Positive terminal on the right.",
                plan="Sound port", side="Leads")
    p.circle(dia/2, dia/2, dia/2)
    p.circle(dia/2, dia/2, d["port_diameter"]/2)
    p.line(dia/2, 0, dia/2, dia, style="axis")
    p.line(0, dia/2, dia, dia/2, style="axis")
    p.rect(0, 0, dia, height, face="side")
    p.line(0, 5.5, dia, 5.5, face="side")
    for x in ((dia-d["pitch"])/2, (dia+d["pitch"])/2):
        p.rect(x-wire/2, height, wire, tail, face="side", style="metal")
    p.labels = {"length": "Ø12.00", "width": "Ø12.00"}
    p.rows = [("Port", "Ø2.30"), ("Body", "8.50"), ("Wire", "Ø0.60 ±0.10"),
              ("Pitch / lead", "6.50 / 5.50"), ("General", "±0.50")]
    return p


def _standoff(d):
    dia, pilot = d["length"], d["pilot_diameter"]
    body = d["body_height"]
    p = Profile("Threaded SMT standoff", dia, dia, d["height"],
                "Würth WA-SMSI 9774015151R p.1 A-A",
                "Thread indicated by callout. Board hole excluded.",
                plan="Pilot end", side="Elevation")
    p.circle(dia/2, dia/2, dia/2)
    p.circle(dia/2, dia/2, pilot/2)
    p.line(0, dia/2, dia, dia/2, style="axis")
    p.line(dia/2, 0, dia/2, dia, style="axis")
    p.rect(0, 0, dia, body, face="side")
    p.rect((dia-pilot)/2, body, pilot, d["pilot_height"], face="side", style="metal")
    p.span = (dia-pilot)/2, (dia+pilot)/2, "Ø3.50"
    p.labels = {"length": "Ø5.10", "width": "Ø5.10"}
    p.rows = [("Thread", "M2.5"), ("Body", "1.50 ±0.10"),
              ("Pilot", "Ø3.50"), ("Pilot depth", "1.40")]
    return p


# Snapshot only fields checked against each source. If a later ingestion alters
# one, require a new review of tolerances, derived spans and orientation.
_RULES = {
    (20, "Murata Electronics", "CSTCE12M0G52-R0", "crystal", "3213"):
        (_resonator, dict(length=3.2, width=1.3, height=.7, terminal_pitch=1.2, terminal_width=.4)),
    (20, "Abracon", "AB26T-32.768KHZ", "crystal", "dt_26"):
        (_watch, dict(diameter_max=2.1, body_length_max=6.2, lead_length_min=6,
                      lead_pitch=.8, wire_diameter=.26)),
    (22, "Bourns", "PEC11R-4215F-S0024", "switch", "rotary_encoder"):
        (_shaft, dict(body_length=12.5, body_width=13.4, body_height=6.5, shaft_diameter=6,
                      shaft_length=15, flat_length=7, bushing_length=5)),
    (22, "Adafruit", "5001", "switch", "rotary_encoder"):
        (_wheel, dict(length=34.4, width=34.4, bezel_diameter=32, scroll_wheel_diameter=22.9,
                      button_diameter=8.1, body_height=6, lead_length=3.5)),
    (23, "BetLux", "BL-M15B883UHR-11", "display", "led_matrix"):
        (_matrix, dict(length=37.6, width=37.6, dot_diameter=3.7, pixel_pitch=4.7, body_height=10.3,
                       lead_diameter=.51, lead_length_below_seat=4.5, row_pitch=28.2, lead_pitch=2.54)),
    (23, "Raspberry Pi", "SC0918", "module", "microcontroller"):
        (_pico, dict(length=21, board_length=51, board_thickness=1, mounting_hole_diameter=2.1,
                     mounting_spacing_x=11.4, mounting_spacing_y=47, antenna_keepout_width=14,
                     antenna_keepout_length=9, usb_overhang=1.3, row_spacing=17.78, pitch=2.54)),
    (25, "Littelfuse", "RXEF025", "fuse", "radial_5_08_mm"):
        (_fuse, dict(maximum_body_width=7.4, maximum_thickness=3, maximum_seated_height=12.7,
                     lead_diameter=.51, minimum_free_lead_length=7.6, minimum_pitch=4.3, maximum_pitch=5.8)),
    (25, "TDK", "VLS5045EX-1R0N", "inductor", "5_mm_x_5_mm"):
        (_choke, dict(length=5, width=5, maximum_height=4.5, terminal_depth=1.3, terminal_width=3.9)),
    (26, "CUI Inc.", "CEM-1203(42)", "buzzer", "magnetic"):
        (_buzzer, dict(length=12, width=12, port_diameter=2.3, body_height=8.5,
                       lead_diameter=.6, lead_length=5.5, pitch=6.5)),
    (26, "Würth Elektronik", "9774015151R", "standoff", "m2_5"):
        (_standoff, dict(length=5.1, width=5.1, height=2.9, body_height=1.5,
                         pilot_diameter=3.5, pilot_height=1.4)),
}


def build(group, part, d):
    key = (group, part.get("manufacturer"), str(part.get("part_number_manufacturer")),
           part.get("taxonomy_2"), part.get("taxonomy_3"))
    if key not in _RULES or part.get("diagram_geometry_unverified"):
        return None
    factory, checked = _RULES[key]
    if not checked.keys() <= d.keys():
        return None
    for field, expected in checked.items():
        if d[field] != expected:
            raise ValueError(f"{key[2]}: conflicting dimension {field}")
    p = factory(d)
    p.sources.update(order=key[2], manufacturer=key[1], checked=checked.copy(), reference=p.reference)
    return p
