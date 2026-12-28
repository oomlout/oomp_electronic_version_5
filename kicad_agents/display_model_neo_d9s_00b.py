"""u-blox NEO module, pin 1 lower left with readable laser marking."""
PART = "electronic_module_gnss_u_blox_neo_d9s_00b"
PACKAGE = "neo_d9s_00b"
BOUNDS = [16., 12.2, 2.4]
PAGE = 18
MARKING = dict(policy="verified_literal", text="NEO-D9S-00B", maximum_width_mm=8.60,
               maximum_height_mm=.92, offset_x_mm=-2.08, offset_y_mm=1.53, physical_aspect=True)
INK = ("plastic", [.014, .015, .016], .45)
MATERIALS = {"carrier": ("plastic", [.018, .058, .038], .42),
             "coating": ("metal", [.58, .55, .49], .34),
             "termination": ("metal", [.80, .49, .14], .31),
             "pin_indicator": INK}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = box(0, 0, .025, 16., 12.2, .77)
    for side in (-1, 1):
        for x in (-7., -5.9, -4.8, -3.7, -2.6, -1.5, -.4, 2.6, 3.7, 4.8, 5.9, 7.):
            bore = cq.Workplane("XY", origin=(x, side*6.1, -.1))
            base = base.cut(bore.circle(.28).extrude(1.))
            land = box(x, side*5.65, 0, .8, .9, .025)
            land = land.union(box(x, side*5.65, .795, .8, .9, .025))
            barrel = bore.circle(.28).extrude(1.).intersect(box(x, side*5.85, 0, .8, .50, .82))
            yield "termination", land.union(barrel).cut(bore.circle(.25).extrude(1.)).val()
    yield "carrier", base.val()
    cover = box(0, 0, .795, 15.04, 11.43, 1.599).edges("|Z").fillet(.38).edges(">Z").fillet(.24)
    for side in (-1, 1):
        for x in (-6.27, -3.44, -.34, 3.44, 6.27):
            cover = cover.cut(box(x, side*5.54, .78, 1.22, .56, .53))
    yield "coating", cover.val()
    dot = cq.Workplane("XY", origin=(-6.35, -4.21, 2.394)).circle(.44).extrude(.006)
    yield "pin_indicator", dot.val()
