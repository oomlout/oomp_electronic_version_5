"""LMT147ZJY12 front, unpowered. Flex proportions estimated from the left photo."""
PART = "electronic_display_tft_1_47_inch_172_x_320_pixel_12_pin_lmt_display_lmt147zjy12"
PACKAGE = "lmt147zjy12"
MPN = "LMT147ZJY12"
BOUNDS = [19.39, 49.48, 1.46]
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

    def rounded(w, d, y, z, height, radius):
        return box(0, y, z, w, d, height).edges("|Z").fillet(radius)

    yield "frame", rounded(19.39, 36.28, 6.6, 0, .89, 2.95).val()
    face = rounded(19.21, 36.12, 6.6, .89, .57, 2.87)
    window = rounded(17.4, 32.35, 7.55, 1.37, .2, 2.6)
    yield "coating", face.cut(window).val()
    yield "lens", rounded(17.4, 32.35, 7.55, 1.37, .089, 2.6).val()
    tail = [(-4.4, -11.54), (5.1, -11.54), (5.1, -14), (6.6, -14),
            (6.6, -21.5), (5.55, -21.5), (5.55, -24.74),
            (-5.55, -24.74), (-5.55, -14), (-4.4, -14)]
    flex = cq.Workplane("XY", origin=(0, 0, .64)).polyline(tail).close().extrude(.11)
    flex = flex.edges("|Z").fillet(.23)
    for x in (-4.65, 5.15):
        flex = flex.cut(cq.Workplane("XY", origin=(x, -20.75, .5)).circle(.43).extrude(.5))
    yield "flex", flex.val()
    for i in range(12):
        x = (5.5-i)*.7
        yield "termination", box(x, -23.69, .75, .40, 2., .02).val()
