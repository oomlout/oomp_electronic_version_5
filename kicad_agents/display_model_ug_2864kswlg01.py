"""UG-2864KSWLG01, unpowered with flex extended. DMX2864SDGF91 A."""
PART = "electronic_display_oled_1_3_inch_128_x_64_pixel_white_30_pin_univision_semicon_ug_2864kswlg01"
PACKAGE = "ug_2864kswlg01"
BOUNDS = [34.5, 35., 1.45]
PAGE = 6
MATERIALS = {
    "ceramic": ("plastic", [.023, .026, .035], .21),
    "coating": ("plastic", [.012, .012, .017], .19),
    "lens": ("plastic", [.032, .027, .051], .11),
    "termination": ("metal", [.84, .53, .16], .31),
    "flex": ("plastic", [.53, .20, .025], .34),
}


def solids():
    import cadquery as cq

    def slab(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "ceramic", slab(0, 6, 0, 34.5, 23, .65).edges("|Z").fillet(.08).val()
    yield "coating", slab(0, 7.9, .65, 34.5, 19.2, .60).edges(">Z").fillet(.05).val()
    bezel = slab(0, 7.9, 1.25, 33.5, 18.2, .20)
    yield "coating", bezel.cut(slab(0, 8.05, 1.36, 29.42, 14.7, .11)).val()
    yield "lens", slab(0, 8.05, 1.36, 29.42, 14.7, .089).val()

    # Alignment marks lie 4.75 mm from the tip along the flared flex.
    edge = [(6, -2.25), (6, -10.613), (11, -13.5), (11, -17.5)]
    outline = edge + [(-x, y) for x, y in reversed(edge)]
    flex = cq.Workplane("XY", origin=(0, 0, .65)).polyline(outline).close().extrude(.08)
    for x in (-8, 8):
        flex = flex.cut(cq.Workplane("XY", origin=(x, -12.75, .6)).circle(.4).extrude(.2))
    yield "flex", flex.val()
    yield "coating", slab(0, -3.75, .73, 14.9, 2.75, .10).edges("|Z").fillet(.28).val()
    for i in range(30):
        yield "termination", slab((i-14.5)*.70, -16.5, .73, .40, 2, .02).val()
