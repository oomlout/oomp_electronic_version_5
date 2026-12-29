"""Zhongjingyuan Ver B, mechanical sheet QG-2864KSWLG22, tail unfolded."""
PART = "electronic_display_oled_1_3_inch_128_x_64_pixel_white_16_pin_zhongjingyuan_zjy130_2864kswlg22"
PACKAGE = "zjy130_2864kswlg22"
PAGE = 5
BOUNDS = [34.5, 48., 1.4]
MATERIALS = {
    "substrate": ("plastic", [.051, .055, .063], .23),
    "coating": ("plastic", [.007, .009, .011], .19),
    "lens": ("plastic", [.019, .022, .027], .16),
    "flex": ("plastic", [.52, .19, .012], .35),
    "termination": ("metal", [.83, .57, .23], .29),
    "driver": ("plastic", [.022, .023, .028], .30),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "substrate", box(0, 12.5, 0, 34.5, 23, .56).val()
    yield "coating", box(0, 14.4, .56, 34.5, 19.2, .77).val()
    yield "lens", box(0, 14.55, 1.33, 29.42, 14.7, .07).val()
    yield "driver", box(0, 3., .56, 15, 2.9, .18).edges("|Z").fillet(.36).val()
    flex = box(0, -11.5, .45, 8.5, 25., .10)
    holes = cq.Workplane("XY").pushPoints([(-3.25,-17.5),(3.25,-17.5)]).circle(.40).extrude(1)
    yield "flex", flex.cut(holes).val()
    yield "substrate", box(0, -21.75, .265, 8.5, 4.5, .185).val()
    for i in range(16):
        yield "termination", box((i-7.5)*.5, -22.5, .55, .3, 3., .015).val()
