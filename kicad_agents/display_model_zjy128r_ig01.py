"""Zhongjingyuan ZJY128R-IG01 Rev A, sheet 4 front view with tail unfolded."""
PART = "electronic_display_tft_1_28_inch_240_x_240_pixel_round_12_pin_zhongjingyuan_zjy128r_ig01"
PACKAGE = "zjy128r_ig01"
PAGE = 4
BOUNDS = [35.6, 50.34, 1.5]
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

    centre = 7.37

    def disc(r, z, h):
        return cq.Workplane("XY", origin=(0, centre, z)).circle(r).extrude(h)

    # Active circle and projecting drive edge share the same centreline.
    frame = disc(17.8, 0, .81).union(box(0, -9.93, 0, 12, 6, .81))
    # Split at the diameter to preserve both extrema in the display mesh.
    frame = frame.edges("|Z").fillet(.43)
    for sign in (-1, 1):
        for side in (-1, 1):
            yield "frame", frame.intersect(box(side * 10, centre + sign * 12, -1, 20, 24, 3)).val()
    bezel = disc(17.60, .81, .69).union(box(0, -9.55, .81, 11.55, 5.4, .69))
    yield "coating", bezel.edges("|Z").fillet(.36).cut(disc(16.2, 1.4, .2)).val()
    yield "lens", disc(16.2, 1.4, .099).val()
    outline = [(-4.2, -12.93), (4.2, -12.93), (4.2, -15), (5.7, -15),
               (5.7, -25.17), (-5.7, -25.17), (-5.7, -15), (-4.2, -15)]
    flex = cq.Workplane("XY", origin=(0, 0, .63)).polyline(outline).close().extrude(.10)
    flex = flex.edges("|Z").fillet(.42)
    for x in (-5, 5):
        flex = flex.cut(cq.Workplane("XY", origin=(x, -21.17, .5)).circle(.5).extrude(.6))
    yield "flex", flex.val()
    for i in range(12):
        x = (5.5-i)*.7
        yield "termination", box(x, -24.17, .73, .35, 2., .015).val()
        yield "termination", box(x, -24.32, .615, .35, 1.7, .015).val()
