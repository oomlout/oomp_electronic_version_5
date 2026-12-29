"""WiseChip UG-6032CSWBGA1 §1.4. Flat display without the board socket."""
PART = "electronic_display_oled_1_8_inch_160_x_32_pixel_white_13_pin_wisechip_ug_6032cswbga1"
PACKAGE = "wisechip_ug_6032cswbga1"
PAGE = 5
BOUNDS = [113.3, 14.94, .3]
MATERIALS = {
    "edge": ("metal", [.55, .51, .42], .34),
    "bezel": ("plastic", [.024, .019, .018], .35),
    "coating": ("plastic", [.035, .061, .054], .17),
    "flex": ("plastic", [.86, .35, .017], .41),
    "termination": ("metal", [.92, .57, .13], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, h):
        return cq.Workplane("XY", origin=(x-56.65, y, z)).box(a, b, h, centered=(True, True, False))

    yield "edge", box(27.65, 0, 0, 55.3, 14.94, .19).edges("|Z").fillet(.22).val()
    yield "bezel", box(25.515, 0, .19, 48.99, 13.35, .08).val()
    yield "coating", box(25.515, 0, .27, 45.096, 9., .03).val()
    yield "bezel", box(52.3, 0, .19, 1.42, 11.8, .11).val()
    outline = [(55.3, 2.6), (57.1, .9), (62.6, .9), (70.87, -1.49),
               (113.3, -1.49), (113.3, -5.69), (70.87, -5.69),
               (62.6, -3.3), (57.1, -3.3), (55.3, -5.)]
    tail = cq.Workplane("XY", origin=(-56.65, 0, .18)).polyline(outline).close().extrude(.07)
    yield "flex", tail.val()
    yield "bezel", box(111.3, -3.59, .068, 4., 4.2, .112).val()
    for i in range(13):
        y = -3.59 + (i-6)*.3
        yield "termination", box(112.18, y, .25, 2.10 if i%2 else 1.1, .2, .018).val()
