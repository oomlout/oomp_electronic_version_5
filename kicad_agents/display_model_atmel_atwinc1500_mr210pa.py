"""Atmel ATWINC1500-MR210PA, Figure 3-2. Display only, antenna along +X."""
PART = "electronic_module_wifi_atmel_atwinc1500_mr210pa"
PACKAGE = "atwinc1500_mr210pa"
PAGE = 9
BOUNDS = [21.72, 14.73, 3.353]
MATERIALS = {
    "mask": ("plastic", [.011, .085, .047], .34),
    "screen": ("metal", [.59, .602, .61], .35),
    "seam": ("metal", [.26, .27, .285], .38),
    "antenna": ("plastic", [.035, .175, .079], .33),
    "termination": ("metal", [.80, .55, .24], .31),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, h, t):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, h, t, centered=(True, True, False))

    def post(x, y, z, r, t):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(t)

    # Each tuple includes an inward unit vector. Sparse rows follow Fig. 3-2.
    contacts = [(-8.19+i*1.016, -7.365, 0, 1) for i in (0, 1, 2, 3, 7, 9, 10, 11, 12)]
    contacts += [(-7.18+i*1.016, 7.365, 0, -1) for i in range(10)]
    contacts += [(-10.86, 5.465-i*1.016, 1, 0) for i in (0, 3, 4, 5, 6, 7, 8, 9, 10)]
    board = box(0, 0, .016, 21.72, 14.73, .781).edges("|Z").fillet(.08)
    for x, y, dx, dy in contacts:
        board = board.cut(post(x, y, -.05, .285, 1.))
        w, h = (.93, .82) if dx else (.82, .93)
        hole = post(x, y, -.05, .23, 1.)
        foot = box(x+dx*w/2, y+dy*h/2, 0, w, h, .016)
        top = box(x+dx*.24, y+dy*.24, .797, .48 if dx else .82, .82 if dx else .48, .016)
        lining = post(x, y, .016, .285, .781).intersect(box(x+dx/2, y+dy/2, .016, 1, 1, .781))
        yield "termination", foot.union(lining).union(top).cut(hole).val()
    yield "mask", board.val()

    # Simplified shield and folded retainers. No literal text established.
    shield = box(-2.73, 0, .813, 13.66, 12.70, 2.54).edges("|Z").fillet(.28)
    yield "screen", shield.edges(">Z").fillet(.17).val()
    for sign in (-1, 1):
        for x in (-6.30, .62):
            yield "seam", box(x, sign*6.361, .86, 2.72, .022, .41).edges("|Y").fillet(.06).val()
            yield "screen", box(x, sign*6.399, .86, 2.61, .054, .35).edges("|Y").fillet(.05).val()
    # Illustration of the meander only. Never use as RF artwork.
    trace = [(5.89, 6.86), (10.04, 6.86), (10.04, 4.39), (7.46, 4.39),
             (7.46, 1.95), (10.04, 1.95), (10.04, -.38), (7.46, -.38),
             (7.46, -2.84), (10.04, -2.84), (10.04, -6.86), (5.46, -6.86)]
    trace_segments = list(zip(trace, trace[1:])) + [((8.7, -4.96), (10.04, -4.96))]
    metal = None
    for (x, y), (u, v) in trace_segments:
        strip = box((x+u)/2, (y+v)/2, .797, abs(u-x)+.39, abs(v-y)+.39, .016)
        metal = strip if metal is None else metal.union(strip)
    yield "antenna", metal.val()
