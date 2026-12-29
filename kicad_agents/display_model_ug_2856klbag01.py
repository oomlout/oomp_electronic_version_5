"""WiseChip SAS1-1U001-A sections 1.2 and 1.4. Display only, unfolded tail."""
PART = "electronic_display_oled_1_51_inch_128_x_56_pixel_light_blue_transparent_24_pin_wisechip_ug_2856klbag01"
PACKAGE = "ug_2856klbag01"
MPN = "UG-2856KLBAG01"
PAGE = 5
BOUNDS = [42.04, 63.22, 1.25]
MATERIALS = {
    "glass": ("lens", [.55, .70, .72], .052),
    "matrix": ("lens", [.26, .40, .45], .080),
    "coating": ("plastic", [.028, .03, .04], .32),
    "flex": ("plastic", [.54, .21, .025], .29),
    "termination": ("metal", [.8, .53, .15], .29),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    end = -31.61
    centre = 31.61 - 10.64
    frame = box(0, 18., 0, 42.04, 27.22, 1.25)
    yield "glass", frame.cut(box(0, centre, -.1, 35.05, 15.32, 1.5)).val()
    yield "matrix", box(0, centre, .012, 35.04, 15.31, 1.22).val()
    yield "coating", box(0, 5.99, .74, 15., 2.6, .46).val()
    flex = box(0, end+18, .39, 12.5, 36, .10)
    for x, y, r in [(-4.25, 25, .40), (4.25, 25, .40), (-5.3, 6, .5), (5.3, 6, .5)]:
        flex = flex.cut(cq.Workplane("XY", origin=(x, end+y, .34)).circle(r).extrude(.24))
    yield "flex", flex.val()
    yield "coating", box(0, end+2, .21, 12.5, 4, .18).val()
    for i in range(24):
        yield "termination", box((i-11.5)*.50, end+1.5, .49, .30, 3, .02).val()
