"""EastRising ER-OLED0.91-1W, unfolded. See outline p. 5. Display illustration only."""
PART = "electronic_display_oled_0_91_inch_128_x_32_pixel_white_15_pin_eastrising_er_oled0_91_1w"
PACKAGE = "er_oled0_91_1w"
BOUNDS = [46.30, 11.50, 1.45]
PAGE = 5
MATERIALS = {
    "ceramic": ("plastic", [.025, .031, .036], .23),
    "coating": ("plastic", [.004, .004, .006], .16),
    "lens": ("plastic", [.01, .014, .018], .09),
    "termination": ("metal", [.83, .47, .15], .32),
    "trace": ("plastic", [.35, .095, .005], .40),
    "pin_indicator": ("plastic", [.50, .16, .012], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    length, depth, height = BOUNDS
    x, y, w, d, cap_w, cap_d, px, py, ax, ay = -8.15, 0, 30, 11.5, 26.6, 11.5, -9.858, .858, 22.384, 5.584
    yield "ceramic", box(x, y, 0, w, d, .64).edges("|Z").fillet(.06).val()
    lid = box(x-(w-cap_w)/2, y+(d-cap_d)/2, .64, cap_w, cap_d, height-.64)
    window = box(px, py, height-.06, ax, ay, .10)
    yield "coating", lid.edges(">Z").fillet(.04).cut(window).val()
    yield "lens", box(px, py, height-.06, ax, ay, .058).val()
    flex = box(15, 0, .66, 16.3, 8, .1).union(box(19.75, 0, .66, 6.8, 11.25, .1))
    for y in (-4.625, 4.625):
        flex = flex.cut(cq.Workplane("XY", origin=(17.35, y, .60)).circle(.40).extrude(.20))
    # Use the neck width to fan the fifteen conductors out to the fingers.
    for i in range(15):
        y = (i-7)*.65
        path = [(7.1, y*.60), (12.2, y*.60), (16.0, y*.78), (18.2, y), (22.25, y)]
        outline = [(x, a-.065) for x, a in path] + [(x, a+.065) for x, a in reversed(path)]
        line = cq.Workplane("XY", origin=(0, 0, .76)).polyline(outline).close().extrude(.006)
        yield "trace", line.val()
        yield "termination", box(22.25, (i-7)*.65, .64, 1.8, .35, .02).val()
    yield "pin_indicator", flex.edges("|Z").fillet(.12).val()
