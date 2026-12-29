"""SFH 4641-Z, dimensional drawing on p. 10. Flat silicone window above a reflector."""
PART = "electronic_led_midled_infrared_940_nm_osram_sfh_4641_z"
PACKAGE = "sfh_4641_z"
BOUNDS = [3.10, 2.25, 1.60]
PAGE = 10
MATERIALS = {
    "ceramic": ("plastic", [.72, .70, .62], .37),
    "termination": ("metal", [.79, .75, .68], .20),
    "coating": ("lens", [.94, .96, .98], .05),
    "pin_indicator": ("metal", [.085, .048, .055], .22),
}


def solids():
    import cadquery as cq

    def box(x, z, w, d, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, 3.10, 2.25, 1.60).edges("|Z").fillet(.035)
    for sign in (-1, 1):
        foot = box(sign*1.225, 0, .65, 2.25, .10).edges("|Z").fillet(.035)
        body = body.cut(foot)
        yield "termination", foot.val()

    # Widths of the isolation gap and reflector profile are visual estimates.
    cup = cq.Workplane("XY", origin=(.35, 0, .80)).circle(.38).workplane(offset=.80).circle(.96).loft()
    lens = cup.union(box(-.73, 1.40, 1.10, .98, .20).edges("|Z").fillet(.17))
    for x, width in ((-1.25, .60), (.58, 1.94)):
        metal = box(x, 1.56, width, 2.25, .04).intersect(body).cut(lens)
        body = body.cut(metal)
        yield "termination", metal.val()
    chip = box(.35, .8, .20, .20, .07)
    yield "pin_indicator", chip.val()
    yield "coating", lens.cut(chip).val()
    yield "ceramic", body.cut(lens).val()
