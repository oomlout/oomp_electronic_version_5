"""WiseChip SAS1-0D042-B §1.4, unfolded UT-0607-P01, viewer facing glass."""
PART = "electronic_display_oled_1_12_inch_128_x_128_pixel_white_22_pin_wisechip_ug_2828tswig01"
PACKAGE = "ug_2828tswig01"
PAGE = 6
BOUNDS = [25.9, 41.2, 1.2]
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

    yield "substrate", box(0, 5.55, 0, 25.9, 30.1, .54).val()
    yield "coating", box(0, 7.4, .54, 25.9, 26.4, .60).val()
    yield "lens", box(0, 7.652, 1.14, 20.076, 20.076, .06).val()
    yield "driver", box(0, -7.55, .54, 15, 2.94, .18).edges("|Z").fillet(.32).val()
    pts = [(-4.65,-9.50),(4.65,-9.50),(4.65,-15.6),(9.65,-15.6),
           (9.65,-20.6),(-9.65,-20.6),(-9.65,-15.6),(-4.65,-15.6)]
    tail = cq.Workplane("XY", origin=(0,0,.42)).polyline(pts).close().extrude(.10)
    holes = cq.Workplane("XY").pushPoints([(-8.65,-16.6),(8.65,-16.6)]).circle(.50).extrude(1)
    yield "flex", tail.edges("|Z").fillet(.24).cut(holes).val()
    for i in range(22):
        yield "termination", box((i-10.5)*.7, -19.70, .52, .4, 1.8, .014).val()
