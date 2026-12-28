"""ams Fig. 18. Open cutaway through the clear moulding. Pin one upper left."""
PART = "electronic_ic_sensor_ambient_light_dfn_6_ams_tsl25911fn"
PACKAGE = "tsl25911fn"
BOUNDS = [2, 2.4, .65]
PAGE = 25
MATERIALS = {
    "substrate": ("plastic", [.37, .21, .049], .29),
    "termination": ("metal", [.83, .49, .11], .25),
    "detector": ("metal", [.18, .057, .023], .21),
    "rim": ("plastic", [.65, .38, .095], .17),
    "die": ("metal", [.056, .037, .026], .27),
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, h, d):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, h, d, centered=(True, True, False))

    yield "substrate", block(0, 0, .097, 2, 2.4, .065).val()
    outer = block(0, 0, .162, 2, 2.4, .488).edges("|Z").fillet(.027)
    yield "rim", outer.cut(block(0, 0, .16, 1.88, 2.28, .51)).edges(">Z").fillet(.012).val()
    yield "die", block(0, 0, .162, 1.10, 1.83, .182).val()
    yield "detector", block(0, -.37, .344, .802, .716, .011).val()
    for sign in (-1, 1):
        for y in (-.65, 0, .65):
            land = block(sign*.625, y, 0, .75, .30, .097)
            if not (sign < 0 and y > 0):
                land = land.edges("|Z").edges("<X" if sign > 0 else ">X").fillet(.148)
            yield "termination", land.val()
            tab = block(sign*.745, y, .162, .39, .37, .06)
            if sign < 0 and y > 0:
                tab = tab.edges("|Z").edges(">X").edges(">Y").chamfer(.085)
            yield "termination", tab.val()
