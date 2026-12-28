"""ER-OLED0.66-1B. Flat, off, viewing side up. PDF p. 5."""
PART = "electronic_display_oled_0_66_inch_64_x_48_pixel_blue_28_pin_eastrising_er_oled0_66_1b"
PACKAGE = "er_oled0_66_1b"
BOUNDS = [18.55, 27.9, 1.45]
PAGE = 5
MATERIALS = {
    "ceramic": ("plastic", [.024, .032, .037], .22),
    "coating": ("plastic", [.006, .007, .009], .19),
    "lens": ("plastic", [.009, .015, .022], .09),
    "termination": ("metal", [.79, .48, .16], .30),
    "flex": ("plastic", [.47, .15, .018], .35),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "ceramic", box(0, 4.90, 0, 18.46, 18.10, .65).edges("|Z").fillet(.06).val()
    cover = box(0, 6.82, .65, 18.46, 14.26, .60)
    yield "coating", cover.edges(">Z").fillet(.05).val()
    polarizer = box(0, 6.82, 1.25, 17.46, 13.26, .20)
    window = box(0, 6.82, 1.38, 13.42, 10.06, .12)
    yield "coating", polarizer.cut(window).val()
    yield "lens", box(0, 6.82, 1.38, 13.42, 10.06, .069).val()
    flex = box(0, -11.45, .65, 18.55, 5, .08)
    flex = flex.union(box(0, -6.6, .65, 11.3, 5.4, .08))
    flex = flex.union(box(0, -2.25, .65, 15, 3.6, .08))
    for x in (-8.375, 8.375):
        flex = flex.cut(cq.Workplane("XY", origin=(x, -9.85, .60)).circle(.40).extrude(.2))
    yield "flex", flex.edges("|Z").fillet(.12).val()
    for i in range(28):
        yield "termination", box((i-13.5)*.65, -13.20, .63, .32, 1.5, .02).val()
