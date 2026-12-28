"""MAX30101EFD+T, Maxim drawing 21-1048 Rev F, detector toward +Y."""
PART = "electronic_sensor_pulse_oximetry_oesip_14_maxim_max30101efd_t"
PACKAGE = "max30101efd_t"
BOUNDS = [3.3, 5.6, 1.55]
PAGE = 9
MATERIALS = {
    "coating": ("plastic", [.025, .027, .034], .35),
    "ceramic": ("plastic", [.072, .074, .083], .38),
    "termination": ("metal", [.79, .61, .28], .24),
    "pin_indicator": ("metal", [.10, .052, .024], .22),
    "lens": ("lens", [.069, .070, .080], .10),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-1.2, 1.2):
        for i in range(-3, 4):
            yield "termination", box(x, i*.8, 0, .70, .30, .018).val()
    base = box(0, 0, .018, 3.3, 5.6, .282)
    index = cq.Workplane("XY", origin=(-.45, 2.2, 0)).circle(.125).extrude(.025)
    yield "ceramic", base.cut(index).val()
    yield "termination", index.intersect(base).val()

    body = box(0, 0, .3, 3.3, 5.6, 1.).edges("|Z").fillet(.045)
    rim = box(0, 0, 1.3, 3.1, 5.4, .05).edges("|Z").fillet(.25)
    for y, d in ((.822, 2.75), (-1.64, 1.094)):
        opening = box(0, y, 1.06, 1.97, d, .32).edges("|Z").fillet(.29)
        body, rim = body.cut(opening), rim.cut(opening)
    yield "coating", body.val()
    yield "ceramic", rim.val()
    yield "pin_indicator", box(0, .92, 1.06, 1.40, 1.95, .04).val()
    for x in (-.43, 0, .43):
        yield "termination", box(x, -1.64, 1.06, .32, .34, .045).val()
        yield "pin_indicator", box(x, -1.64, 1.105, .24, .26, .024).val()
        yield "termination", box(x, .35, 1.10, .09, .08, .016).val()
    yield "lens", box(0, 0, 1.35, 3.1, 5.4, .20).edges("|Z").fillet(.25).val()
