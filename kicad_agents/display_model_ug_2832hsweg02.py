"""Unfolded UG-2832HSWEG02 per outline and §1.2. Flex bends and internal layers illustrative."""
PART = "electronic_display_oled_0_91_inch_128_x_32_pixel_14_pin_univision_ug_2832hsweg02"
PACKAGE = "ug_2832hsweg02"
BOUNDS = [40.50, 11.50, 1.45]
PAGE = 7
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
    x, y, w, d, cap_w, cap_d, px, py, ax, ay = -5.25, 0, 30, 11.5, 26.6, 11.5, -6.958, .858, 22.384, 5.584
    yield "ceramic", box(x, y, 0, w, d, .64).edges("|Z").fillet(.06).val()
    lid = box(x-(w-cap_w)/2, y+(d-cap_d)/2, .64, cap_w, cap_d, height-.64)
    window = box(px, py, height-.06, ax, ay, .10)
    yield "coating", lid.edges(">Z").fillet(.04).cut(window).val()
    yield "lens", box(px, py, height-.06, ax, ay, .058).val()
    # Right end X=20.25. Row centre Y=-1.15. Hole pair 6.10 from tip.
    outline = [(9.75, -4.64), (13.45, -4.64), (16.25, -5.65), (20.25, -5.65),
               (20.25, 3.35), (16.25, 3.35), (13.45, 2.34), (9.75, 2.34)]
    flex = cq.Workplane("XY", origin=(0, 0, .66)).polyline(outline).close().extrude(.07)
    for y in (-4.25, 1.95):
        flex = flex.cut(cq.Workplane("XY", origin=(14.15, y, .60)).circle(.40).extrude(.20))
    for i in range(14):
        for z in (.645, .73):
            yield "termination", box(19.25, -1.15+(i-6.5)*.62, z, 2, .32, .015).val()
    yield "pin_indicator", flex.val()
