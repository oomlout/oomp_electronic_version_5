"""Adafruit 398. Supplied bare module, with the header strips removed."""
PART = "electronic_display_lcd_16_x_2_character_rgb_backlight_18_pin_adafruit_398"
MPN = "398"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://cdn-shop.adafruit.com/datasheets/rgblcddimensions.gif"
PACKAGE = "adafruit_398"
BOUNDS = [80., 36., 13.]
MATERIALS = {
    "pcb": ("plastic", [.009, .045, .22], .39),
    "coating": ("plastic", [.014, .015, .017], .34),
    "lens": ("plastic", [.20, .248, .137], .19),
    "termination": ("metal", [.77, .59, .31], .36),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-9, 16):
        yield "coating", cq.Workplane("XY").center(x, 0).circle(5.6).extrude(2.8).edges("<Z").fillet(1.8).val()
    board = box(0, 0, 2.8, 80, 36, 1.6)
    holes = [(x, y) for x in (-37.5, 37.5) for y in (-15.5, 15.5)]
    rows = [(-32 + 2.54*i, y) for y in (-15.5, 15.5) for i in range(18)]
    for points, r, outer in [(holes, 1.25, 2.1), (rows, .5, .9)]:
        board = board.faces(">Z").workplane(centerOption="ProjectedOrigin").pushPoints(points).hole(2*r)
        rings = cq.Workplane("XY", origin=(0, 0, 4.4)).pushPoints(points).circle(outer).circle(r).extrude(.035)
        yield "termination", rings.val()
    yield "pcb", board.val()
    bezel = box(0, 0, 4.4, 71.3, 26.3, 8.6).edges("|Z").fillet(.65).edges(">Z").fillet(.45)
    window = box(0, 0, 12, 64.5, 16.4, 2).edges("|Z").fillet(.4)
    yield "coating", bezel.cut(window).val()
    yield "lens", box(0, 0, 12, 64.5, 16.4, .44).edges("|Z").fillet(.4).val()
