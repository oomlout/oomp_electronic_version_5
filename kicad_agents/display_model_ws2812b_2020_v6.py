"""Worldsemi WS2812B-2020-V6 p. 2, rotated 180° into KiCad's top view."""
PART = "electronic_led_2020_rgb_ws2812b_worldsemi_ws2812b_2020_v6"
PACKAGE = "ws2812b_2020_v6"
BOUNDS = [2., 2., .84]
PAGE = 2
MATERIALS = {
    "ceramic": ("plastic", [.78, .76, .68], .31),
    "termination": ("metal", [.67, .68, .69], .24),
    "coating": ("lens", [.71, .72, .65], .25),
    "pin_indicator": ("plastic", [.046, .043, .044], .23),
}


def solids():
    import cadquery as cq
    # The PCB drawing locates the underside polarity stripe toward GND and DO.
    # Side castellations, optical encapsulation and die topography are illustrative.
    def box(x, y, z, dx, dy, dz):
        return cq.Workplane("XY", origin=(x, y, z)).box(dx, dy, dz, centered=(True, True, False))

    body = box(0, 0, .024, 2., 2., .256)
    for side in (-1, 1):
        for y in (-.55, .55):
            bore = cq.Workplane("XY", origin=(side, y, -.01)).circle(.20).extrude(.32)
            lip = cq.Workplane("XY", origin=(side, y, .023)).circle(.226).extrude(.257)
            body = body.cut(lip)
            metal = lip.intersect(box(0, 0, .02, 2., 2., .27))
            for z in (0, .28):
                metal = metal.union(box(side * .765, y, z, .47, .70, .024))
            yield "termination", metal.cut(bore).val()
    yield "ceramic", body.val()
    yield "pin_indicator", box(-.185, 0, .011, .30, 2., .013).val()
    yield "pin_indicator", box(0, -.33, .28, .68, .34, .046).val()
    for x in (-.255, 0, .255):
        yield "termination", box(x, .265, .28, .136, .18, .041).val()
    yield "coating", box(0, 0, .326, 1., 1.97, .514).edges(">Z").fillet(.035).val()
