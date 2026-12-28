"""SunLED XDSB7866 V6-Z p. 1, top view. Pin 1 lower right by bevel."""
PART = "electronic_led_3528_rgb_common_cathode_sunled_xzm2crkm2dgfbb45sccb"
PACKAGE = "sunled_xzm2crkm2dgfbb45sccb"
BOUNDS = [3.5, 2.8, 1.9]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.78, .76, .69], .31),
    "pin_indicator": ("metal", [.62, .43, .18], .26),
    "coating": ("lens", [.89, .89, .84], .17),
    "termination": ("metal", [.72, .74, .72], .28),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # The bevel is at the red anode. The common cathode is immediately above.
    body = box(0, 0, .15, 3.2, 2.8, 1.75).edges("|Z").fillet(.045)
    bevel = (cq.Workplane("XY", origin=(0, 0, 1.12))
             .polyline([(1.7, -1.5), (.56, -1.5), (1.7, -.36)]).close().extrude(.9))
    cup = cq.Solid.makeCone(.95, 1.2, .8, (0, 0, 1.1))
    yield "ceramic", body.cut(bevel).cut(cup).val()
    for x, y in [(-.37, .37), (-.37, -.37), (.37, -.37)]:
        yield "pin_indicator", box(x, y, 1.1, .225, .225, .045).val()
    yield "coating", cq.Solid.makeCone(.965, 1.195, .748, (0, 0, 1.147))
    for sign in (-1, 1):
        for y in (-.725, .725):
            foot = box(sign*1.35, y, 0, .8, .75, .15)
            lip = box(sign*1.675, y, .15, .15, .75, .95)
            yield "termination", foot.union(lip).edges("|Y").fillet(.035).val()
