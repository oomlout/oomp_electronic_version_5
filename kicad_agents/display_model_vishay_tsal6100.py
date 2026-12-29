"""Vishay 81009 p. 4. TSAL6100 in bulk, full leads. Cathode left."""
PART = "electronic_led_5_mm_infrared_940nm_blue_gray_vishay_tsal6100"
PACKAGE = "vishay_tsal6100"
BOUNDS = [5.4, 5.8, 35.2]
PAGE = 4
MATERIALS = {
    "lens": ("lens", [.042, .081, .157], .167),
    "termination": ("metal", [.63, .637, .64], .29),
    "die": ("plastic", [.064, .072, .122], .31),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Preserve cardinal points of the clipped flange during triangulation.
    quarter = cq.Workplane("XY", origin=(0, 0, 26.5)).circle(2.9).extrude(1.)
    quarter = quarter.intersect(box(2., 2., 26., 4., 4., 2.)).val()
    half = quarter.fuse(quarter.mirror("YZ")).cut(box(-3., 0, 26., 1., 7., 2.).val())
    rim = half.fuse(half.mirror("XZ"))
    barrel = cq.Workplane("XY", origin=(0, 0, 27.5)).circle(2.5).extrude(5.21)
    dome = cq.Solid.makeSphere(2.49, (0, 0, 32.71), (0, 0, 1), 0, 90)
    yield "lens", rim.fuse(barrel.val(), dome)
    for x, start in ((-1.27, 1.), (1.27, 0.)):
        lead = box(x, 0, start, .5, .5, 30.5-start)
        lead = lead.union(box(x, 0, 23., .6, .5, 1.15)).edges("|Z").fillet(.022)
        yield "termination", lead.val()
    yield "termination", box(-.59, 0, 30.4, 1.88, .51, .3).val()
    yield "termination", cq.Workplane("XY", origin=(0, 0, 30.67)).circle(.57).extrude(.25).val()
    yield "die", box(0, 0, 30.92, .43, .43, .08).val()
