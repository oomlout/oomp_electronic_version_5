"""SparkFun LCD-00255. Front display, no user text."""
PART = "electronic_display_lcd_16_x_2_character_green_backlight_16_pin_sparkfun_lcd_00255"
PACKAGE = "lcd00255"
PAGE = 1
BOUNDS = [80., 36., 13.5]
MATERIALS = {
    "pcb": ("plastic", [.49, .019, .009], .39),
    "coating": ("plastic", [.014, .015, .017], .34),
    "lens": ("plastic", [.20, .248, .137], .19),
    "termination": ("metal", [.77, .59, .31], .36),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-17, 18):
        yield "coating", cq.Workplane("XY").center(x, 0).circle(5.6).extrude(3.3).edges("<Z").fillet(1.8).val()
    board = box(0, 0, 3.3, 80, 36, 1.6)
    holes = [(x, y) for x in (-37.5, 37.5) for y in (-15.5, 15.5)]
    rows = [(-32 + 2.54*i, y) for y in (15.5,) for i in range(16)]
    for points, r, outer in [(holes, 1.25, 2.1), (rows, .5, .9)]:
        board = board.faces(">Z").workplane(centerOption="ProjectedOrigin").pushPoints(points).hole(2*r)
        rings = cq.Workplane("XY", origin=(0, 0, 4.9)).pushPoints(points).circle(outer).circle(r).extrude(.035)
        yield "termination", rings.val()
    yield "pcb", board.val()
    bezel = box(0, 0, 4.9, 71.3, 26.3, 8.6).edges("|Z").fillet(.65).edges(">Z").fillet(.45)
    window = box(0, 0, 12.5, 64.5, 16.4, 2).edges("|Z").fillet(.4)
    yield "coating", bezel.cut(window).val()
    yield "lens", box(0, 0, 12.5, 64.5, 16.4, .44).edges("|Z").fillet(.4).val()
