"""Truly JD-T18003-T01 p. 5, nominal unfolded envelope. Flex extension estimated."""
PART = "electronic_display_tft_1_8_inch_128_x_160_pixel_14_pin_truly_semiconductors_jd_t18003_t01"
PACKAGE = "jd_t18003_t01"
PAGE = 5
BOUNDS = [34., 58.08, 2.65]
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

    yield "frame", box(0, 6.125, 0, 34, 45.83, 1.73).edges("|Z").fillet(.22).val()
    yield "coating", box(0, 6.125, 1.73, 33.82, 45.66, .70).edges("|Z").fillet(.15).val()
    face = box(0, 8.73, 2.43, 32.86, 38.54, .22)
    active = box(0, 8.73, 2.57, 28.03, 35.04, .10)
    yield "coating", face.cut(active).val()
    yield "lens", box(0, 8.73, 2.57, 28.03, 35.04, .079).val()
    outline = [(-9., -16.79), (9., -16.79), (9., -19.), (14.6, -19.),
               (14.6, -27.), (10.6, -27.), (10.1, -29.04), (-10.1, -29.04),
               (-10.6, -27.), (-14.6, -27.), (-14.6, -19.), (-9., -19.)]
    flex = cq.Workplane("XY", origin=(0, 0, 1.92)).polyline(outline).close().extrude(.10)
    for x in (-12.80, 7.65):
        flex = flex.cut(cq.Workplane("XY", origin=(x, -25.04, 1.85)).circle(.50).extrude(.3))
    yield "flex", flex.edges("|Z").fillet(.45).val()
    yield "coating", box(-10.26, -22.8, 2.02, 2.42, 3.28, .42).val()
    for i in range(14):
        x = (6.5-i)*.80
        yield "termination", box(x, -28.29, 2.02, .50, 1.5, .02).val()
        yield "termination", box(x, -28.29, 1.90, .50, 1.5, .02).val()
