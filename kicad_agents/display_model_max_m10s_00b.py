"""u-blox UBX-20035208 R08, figures 4 and 6. Pin 1 at lower left."""
PART = "electronic_module_gnss_u_blox_max_m10s_00b"
PACKAGE = "max_m10s_00b"
BOUNDS = [10.1, 9.7, 2.5]
PAGE = 20
MARKING = dict(policy="verified_literal", text="MAX-M10S", maximum_width_mm=5.82,
               maximum_height_mm=.95, rotation_degrees=90, offset_x_mm=3.26,
               offset_y_mm=.54, physical_aspect=True)
MATERIALS = {"carrier": ("plastic", [.018, .058, .038], .42),
             "coating": ("metal", [.58, .55, .49], .34),
             "termination": ("metal", [.80, .49, .14], .31),
             "pin_indicator": ("plastic", [.014, .015, .016], .45)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = box(0, 0, .025, 10.1, 9.7, .71)
    for side in (-1, 1):
        for i in range(-4, 5):
            x = i * 1.1
            w = .7 if abs(i) == 4 else .8
            bore = cq.Workplane("XY", origin=(x, side * 4.85, -.1))
            base = base.cut(bore.circle(.23).extrude(1.))
            land = box(x, side*4.35, 0, w, 1., .025)
            land = land.union(box(x, side*4.35, .735, w, 1., .025))
            barrel = bore.circle(.23).extrude(1.).intersect(box(x, side*4.6, 0, w, .50, .76))
            yield "termination", land.union(barrel).cut(bore.circle(.20).extrude(1.)).val()
    yield "carrier", base.val()
    cover = box(0, 0, .76, 9.08, 9.10, 1.734).edges("|Z").fillet(.32).edges(">Z").fillet(.36)
    for side in (-1, 1):
        for x in (-1.58, 1.58):
            cover = cover.cut(box(x, side*4.42, .75, 1.55, .55, .29))
    yield "coating", cover.val()
    dot = cq.Workplane("XY", origin=(-3.52, -3.14, 2.494)).circle(.32).extrude(.006)
    yield "pin_indicator", dot.val()
