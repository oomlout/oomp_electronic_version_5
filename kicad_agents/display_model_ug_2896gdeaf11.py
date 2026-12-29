"""UG-2896GDEAF11 flat panel from the mechanical drawing on PDF page 5."""
PART = "electronic_display_oled_1_27_inch_128_x_96_pixel_rgb_30_pin_wisechip_ug_2896gdeaf11"
PACKAGE = "ug_2896gdeaf11"
PAGE = 5
BOUNDS = [33.7, 41.25, 1.60]
MATERIALS = {
    "frame": ("plastic", [.056, .060, .062], .36),
    "coating": ("plastic", [.006, .007, .008], .20),
    "lens": ("plastic", [.012, .016, .022], .105),
    "flex": ("plastic", [.51, .19, .014], .36),
    "termination": ("metal", [.79, .50, .21], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, length, _ = BOUNDS
    end = -length / 2
    active_y = -end - 2.80 - 19.28 / 2
    yield "frame", box(0, 7.175, 0, w, 26.9, 1.4).edges("|Z").fillet(.12).val()
    face = box(0, 8.175, 1.40, w-1, 26.9-2.5, .20)
    active = box(0, active_y, 1.54, 25.708, 19.28, .12)
    yield "coating", face.cut(active).val()
    yield "lens", box(0, active_y, 1.54, 25.708, 19.28, .059).val()
    edge = [(13.915, 14.35), (13.915, 6), (7.75, 3.4), (7.75, 0)]
    outline = edge + [(-x, y) for x, y in reversed(edge)]
    flex = cq.Workplane("XY", origin=(0, end, .84)).polyline(outline).close().extrude(.09)
    for x in (-12., 12.):
        flex = flex.cut(cq.Workplane("XY", origin=(x, end+5.35, .80)).circle(.50).extrude(.24))
    yield "flex", flex.val()
    yield "coating", box(0, end+2, .65, 15.5, 4, .19).val()
    for i in range(30):
        yield "termination", box((i-14.5)*.50, end+1.5, .93, .30, 3, .02).val()
