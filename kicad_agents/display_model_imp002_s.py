"""Electric Imp imp002-s, pp. 10–11. Antenna north, label from BOB-12958."""
PART = "electronic_module_wifi_electric_imp_imp002_s"
PACKAGE = "imp002_s"
BOUNDS = [25., 31., 1.7]
PAGE = 11
MARKING = dict(policy="verified_literal", text="electric imp\nMODEL: IMP002",
               maximum_width_mm=13.4, maximum_height_mm=3.8,
               rotation_degrees=90, physical_aspect=True)
INK = ("plastic", [.041, .043, .049], .55)
MATERIALS = {"pcb": ("plastic", [.016, .142, .073], .47),
             "coating": ("plastic", [.84, .84, .83], .55),
             "shield": ("metal", [.64, .63, .59], .34),
             "termination": ("metal", [.69, .65, .53], .34),
             "trace": ("metal", [.41, .28, .093], .46),
             "chip": ("plastic", [.025, .022, .022], .43)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    board = box(0, 0, .025, 25, 31, .35)
    points = [(s*12.5, 5.8-1.7*i) for s in (-1, 1) for i in range(13)]
    points.extend((1.7*i, -15.5) for i in range(-4, 5))
    holes = cq.Workplane("XY").pushPoints(points).circle(.34).extrude(.42)
    yield "pcb", board.cut(holes).val()
    for x, y in points:
        horizontal = y != -15.5
        dx = (-.75 if x > 0 else .75) if horizontal else 0
        dy = 0 if horizontal else .75
        w, d = (1.5, 1.) if horizontal else (1., 1.5)
        hole = cq.Workplane("XY", origin=(x, y, 0)).circle(.30).extrude(.41)
        copper = box(x+dx, y+dy, 0, w, d, .4).cut(hole)
        core = box(x+dx, y+dy, .025, w+.1, d+.1, .35)
        core = core.cut(cq.Workplane("XY", origin=(x, y, 0)).circle(.34).extrude(.41))
        yield "termination", copper.cut(core).val()
    yield "shield", box(0, -5.2, .375, 22.36, 17.72, 1.27).edges("|Z").fillet(.21).edges(">Z").fillet(.13).val()
    yield "coating", box(0, -5.2, 1.645, 21.68, 17.05, .055).val()
    # Approximate trace and discrete details only. Do not use for RF layout.
    for x, y, w, d in [(0, 14, 22, 1.15), (-10.42, 10.75, 1.16, 5.35), (-8.02, 10.75, 1.16, 5.35)]:
        yield "trace", box(x, y, .375, w, d, .021).val()
    for x in (-10.4, 10.4):
        yield "termination", cq.Workplane("XY", origin=(x, 6, .375)).circle(.81).extrude(.03).val()
    for x in (-8.25, -6.3, -2.8, .5, 3.6, 4.7, 7.3):
        yield "chip", box(x, 5.4, .375, .61, 1.1, .44).val()
        for y in (4.77, 6.03):
            yield "termination", box(x, y, .375, .63, .16, .45).val()
