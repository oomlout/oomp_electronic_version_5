"""Tianma TM022HDH26 V1.0 p. 20. Display only, unfolded tail along -Y."""
PART = "electronic_display_tft_2_2_inch_240_x_320_pixel_14_pin_tianma_tm022hdh26"
PACKAGE = "tm022hdh26"
PAGE = 20
BOUNDS = [40.10, 75.20, 3.55]
MATERIALS = {
    "frame": ("metal", [.44, .45, .46], .35),
    "coating": ("plastic", [.010, .011, .012], .22),
    "lens": ("plastic", [.013, .019, .025], .105),
    "flex": ("plastic", [.52, .191, .017], .38),
    "trace": ("metal", [.56, .23, .048], .42),
    "termination": ("metal", [.80, .55, .24], .30),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, h, t):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, h, t, centered=(True, True, False))

    def post(x, y, z, r, t):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(t)

    # Front view. Panel top 37.60, bottom -17.60. Pegs on the rear face.
    yield "frame", box(0, 10., 1.2, 40.10, 55.20, 1.40).edges("|Z").fillet(.32).val()
    for x, y in [(-18.50, 32.), (18.50, 32.), (-18.50, -14.50)]:
        yield "frame", post(x, y, 0, .50, 1.20).edges("<Z").chamfer(.065).val()
    yield "coating", box(0, 10, 2.60, 39.75, 54.88, .52).edges("|Z").fillet(.28).val()
    # Active rectangle is inset 2.96 down from the module top.
    glass = box(0, 12.08, 3.12, 36.96, 48.20, .43).edges("|Z").fillet(.18).edges(">Z").chamfer(.05)
    window = box(0, 12.08, 3.45, 33.84, 45.12, .15)
    yield "coating", glass.cut(window).val()
    yield "lens", box(0, 12.08, 3.45, 33.84, 45.12, .099).val()

    outline = [(-10.36, -17.60), (10.36, -17.60), (10.36, -32.78),
               (7.95, -32.78), (7.95, -37.60), (-7.95, -37.60),
               (-7.95, -32.78), (-10.36, -32.78)]
    flex = cq.Workplane("XY", origin=(0, 0, 2.35)).polyline(outline).close().extrude(.105)
    flex = flex.edges("|Z").fillet(.42)
    for x in (-6.65, 6.65):
        flex = flex.cut(post(x, -36.60, 2.21, .50, .40))
    for x in (-8.50, 8.50):
        flex = flex.cut(post(x, -26.24, 2.21, .42, .40))
    yield "flex", flex.val()
    # Reverse-side protected component region and insulation patch.
    yield "coating", box(0, -20.75, 1.66, 16.42, 2.50, .69).edges("|Z").fillet(.14).val()
    yield "coating", box(7.25, -29.77, 1.98, 6., 5., .37).edges("|Z").fillet(.18).val()
    # The two exposed lengths differ on the front and back.
    for i in range(14):
        x = (i - 6.5)*.8
        yield "termination", box(x, -36.45, 2.455, .46, 2.30, .016).val()
        yield "termination", box(x, -36.70, 2.334, .46, 1.80, .016).val()
        yield "trace", box(x, -33.50, 2.455, .145, 3.60, .004).val()
