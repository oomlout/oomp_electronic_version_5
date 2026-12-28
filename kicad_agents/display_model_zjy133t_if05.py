"""Rev B panel drawing p. 5. Flex unfolded, pin one at viewer's right."""
PART = "electronic_display_tft_1_3_inch_240_x_240_pixel_24_pin_zhongjingyuan_zjy133t_if05"
PACKAGE = "zjy133t_if05"
PAGE = 5
BOUNDS = [26.16, 44.15, 1.50]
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

    yield "frame", box(0, 7.465, 0, 26.16, 29.22, .88).edges("|Z").fillet(.16).val()
    yield "coating", box(0, 8.815, .88, 25.8, 26.40, .46).edges("|Z").fillet(.12).val()
    face = box(0, 9.045, 1.34, 25.50, 25.40, .16)
    active = box(0, 9.045, 1.435, 23.40, 23.40, .12)
    yield "coating", face.cut(active).val()
    yield "lens", box(0, 9.045, 1.435, 23.40, 23.40, .064).val()
    outline = [(-9, -7.145), (8.3, -7.145), (6.6, -9), (6.6, -11.2),
               (8.4, -12.35), (10.85, -12.35), (10.85, -15.5), (9.06, -17.7),
               (9.06, -22.075), (-3.44, -22.075), (-3.44, -10.5)]
    flex = cq.Workplane("XY", origin=(0, 0, 1.03)).polyline(outline).close().extrude(.09)
    for x in (-2.5, 8.1):
        flex = flex.cut(cq.Workplane("XY", origin=(x, -16.4, 1)).circle(.38).extrude(.4))
    yield "flex", flex.edges("|Z").fillet(.20).val()
    yield "coating", box(2.81, -20.075, .84, 12.50, 4, .19).val()
    for i in range(24):
        yield "termination", box(2.81 + (11.5-i)*.50, -20.575, 1.12, .30, 3, .02).val()
