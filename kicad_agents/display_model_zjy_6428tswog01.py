"""ZhongJY ZJY-6428TSWOG01 §1.4, QT1107P11 unfolded with glass facing viewer."""
PART = "electronic_display_oled_1_3_inch_64_x_128_pixel_white_13_pin_zhongjingyuan_zjy_6428tswog01"
PACKAGE = "zjy_6428tswog01"
PAGE = 5
BOUNDS = [17.1, 47.1, 1.43]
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

    yield "substrate", box(0, 5.65, 0, 17.1, 35.8, .70).val()
    yield "coating", box(0, 7.25, .70, 17.1, 32.6, .67).val()
    yield "lens", box(0, 7.34, 1.37, 14.70, 29.42, .06).val()
    yield "driver", box(0, -10.6, .70, 12.4, 2.5, .2).edges("|Z").fillet(.25).val()
    pts = [(-4.65,-12.25),(4.65,-12.25),(4.65,-18.55),(6.2,-18.55),
           (6.2,-23.55),(-6.2,-23.55),(-6.2,-18.55),(-4.65,-18.55)]
    tail = cq.Workplane("XY", origin=(0,0,.58)).polyline(pts).close().extrude(.12)
    holes = cq.Workplane("XY").pushPoints([(-5.2,-19.55),(5.2,-19.55)]).circle(.50).extrude(1)
    yield "flex", tail.edges("|Z").fillet(.26).cut(holes).val()
    for i in range(13):
        yield "termination", box((i-6)*.7, -22.65, .70, .35, 1.8, .014).val()
