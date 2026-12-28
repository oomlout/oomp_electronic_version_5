"""Unfolded UG-9664HDDAG01 per outline and §1.2. Flex bends and internal layers illustrative."""
PART = "electronic_display_oled_0_95_inch_96_x_64_pixel_23_pin_univision_ug_9664hddag01"
PACKAGE = "ug_9664hddag01"
BOUNDS = [25.70, 32.98, 1.50]
PAGE = 6
MATERIALS = {
    "ceramic": ("plastic", [.025, .031, .036], .23),
    "coating": ("plastic", [.004, .004, .006], .16),
    "lens": ("plastic", [.01, .014, .018], .09),
    "termination": ("metal", [.83, .47, .15], .32),
    "pin_indicator": ("plastic", [.50, .16, .012], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    length, depth, height = BOUNDS
    x, y, w, d, cap_w, cap_d, px, py, ax, ay = 0, 5.39, 25.7, 22.2, 25.7, 17.65, 0, 7.68, 20.14, 13.42
    yield "ceramic", box(x, y, 0, w, d, .64).edges("|Z").fillet(.06).val()
    lid = box(x-(w-cap_w)/2, y+(d-cap_d)/2, .64, cap_w, cap_d, height-.64)
    window = box(px, py, height-.06, ax, ay, .10)
    yield "coating", lid.edges(">Z").fillet(.04).cut(window).val()
    yield "lens", box(px, py, height-.06, ax, ay, .058).val()
    flex = box(0, -11.1, .66, 14, 10.78, .12).union(box(0, -13.09, .66, 18, 6.8, .12))
    for x in (-8, 8):
        flex = flex.cut(cq.Workplane("XY", origin=(x, -12.49, .60)).circle(.50).extrude(.20))
    for i in range(23):
        yield "termination", box((i-11)*.7, -15.49, .64, .4, 2, .02).val()
    yield "pin_indicator", flex.edges("|Z").fillet(.12).val()
