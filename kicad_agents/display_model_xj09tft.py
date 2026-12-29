"""Xinjing XJ0.9TFT-13PIN, PDF p. 3. Unfolded, viewed from front."""
PART = "electronic_display_tft_0_9_inch_80_x_160_pixel_13_pin_xinjing_xj0_9tft_13pin"
PACKAGE = "xj09tft"
PAGE = 3
BOUNDS = [15.40, 39.50, 1.90]
MATERIALS = {
    "frame": ("metal", [.43, .45, .46], .36),
    "coating": ("plastic", [.006, .007, .008], .20),
    "lens": ("plastic", [.012, .016, .022], .105),
    "flex": ("plastic", [.51, .19, .014], .36),
    "termination": ("metal", [.79, .50, .21], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "frame", box(0, 6.25, 0, 15.4, 27, 1.12).edges("|Z").fillet(.16).val()
    yield "coating", box(0, 6.35, 1.12, 15, 25.8, .55).edges("|Z").fillet(.12).val()
    face = box(0, 6.35, 1.67, 14.84, 25.65, .23)
    active = box(0, 7.67, 1.84, 11.52, 20.16, .12)
    yield "coating", face.cut(active).val()
    yield "lens", box(0, 7.67, 1.84, 11.52, 20.16, .059).val()
    outline = [(-5, -7.25), (5, -7.25), (5, -10.25), (7.5, -10.25),
               (7.5, -19.75), (-7.5, -19.75), (-7.5, -10.25), (-5, -10.25)]
    flex = cq.Workplane("XY", origin=(0, 0, 1.18)).polyline(outline).close().extrude(.09)
    flex = flex.edges("|Z").fillet(.55)
    for x in (-6.30, 6.30):
        flex = flex.cut(cq.Workplane("XY", origin=(x, -18.75, 1)).circle(.4).extrude(.4))
    yield "flex", flex.val()
    for i in range(13):
        x = (i-6)*.80
        yield "termination", box(x, -18.65, 1.27, .40, 2.2, .02).val()
        yield "termination", box(x, -18.90, 1.16, .40, 1.7, .02).val()
