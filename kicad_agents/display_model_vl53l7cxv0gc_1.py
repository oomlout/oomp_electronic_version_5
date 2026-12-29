"""ST DS13865 Rev 8 Figs. 21, 22 and 26. Top view after liner removal."""
PART = "electronic_ic_sensor_time_of_flight_multizone_lga_16_stmicroelectronics_vl53l7cxv0gc_1"
PACKAGE = "vl53l7cxv0gc_1"
BOUNDS = [6.4, 3.03, 1.6]
PAGE = 31
MARKING = dict(policy="verified_literal", text="L7", physical_aspect=True,
               maximum_width_mm=.73, maximum_height_mm=.49,
               offset_x_mm=-2.71, offset_y_mm=-1.14)
INK = ("plastic", [.004, .004, .004], .58)
MATERIALS = {
    "ceramic": ("plastic", [.016, .083, .039], .45),
    "coating": ("plastic", [.019, .020, .021], .46),
    "termination": ("metal", [.74, .58, .27], .31),
    "optic": ("metal", [.52, .32, .033], .19),
    "recess": ("plastic", [.007, .008, .009], .48),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for i in range(-3, 4):
            x, y = .75*i, sign*1.05
            land = box(x, y, 0, .5, .5, .018)
            if i == 3 and sign == -1:
                land = land.union(box(x+.15, y+.30, 0, .20, .10, .018))
            yield "termination", land.val()
        yield "termination", box(2.65*sign, 0, 0, .5, .5, .018).val()
    yield "termination", box(0, 0, 0, 2.316, 1.2, .018).val()
    yield "ceramic", box(0, 0, .018, 6.2, 2.83, .252).val()
    body = box(0, 0, .27, 6.4, 3.03, 1.33).edges("|Z").fillet(.075)
    for sign in (-1, 1):
        body = body.cut(box(-.28, sign*1.515, .26, 1.85, .14, 1.36))
    body = body.edges(">Z").fillet(.015)
    dimple = cq.Workplane("XY", origin=(2.25, -1.05, 1.55)).circle(.145).extrude(.08)
    body = body.cut(dimple)
    for x, y, w, h in ((-2.63, .94, .98, .98), (-1.76, -.10, 1.12, 1.23),
                       (.28, -.10, 2.12, 1.35), (2.24, -.10, .92, 1.16)):
        cut = box(x, y, 1.44, w, h, .20).edges("|Z").fillet(.065)
        body = body.cut(cut)
        yield "recess", cut.intersect(box(x, y, 1.44, w, h, .05)).val()
    yield "optic", cq.Workplane("XY", origin=(-1.76, -.10, 1.49)).circle(.21).extrude(.065).val()
    yield "optic", box(2.24, -.10, 1.49, .70, .80, .065).edges("|Z").fillet(.085).val()
    for x in (-.54, -.18, .17, .56, .96, 1.17):
        yield "coating", box(x, -.10, 1.49, .065, 1.23, .078).val()
    yield "coating", body.val()
