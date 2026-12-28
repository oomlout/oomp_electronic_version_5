"""ST LIS2MDLTR. Top view, pin one at upper left."""
PART = "electronic_ic_sensor_magnetometer_lga_12_stmicroelectronics_lis2mdltr"
PACKAGE = "lis2mdltr"
BOUNDS = [2, 2, 0.7]
PAGE = 37
MATERIALS = {
    "coating": ("plastic", [.017, .019, .023], .47),
    "ceramic": ("plastic", [.033, .032, .039], .42),
    "termination": ("metal", [.74, .63, .45], .34),
    "pin_indicator": ("plastic", [.43, .42, .38], .44),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, d, h = BOUNDS
    for sign in (-1, 1):
        for i in range(4):
            y = (i - 1.5)*0.5
            yield "termination", box(sign*0.7625, y, 0, 0.275, 0.25, .015).val()
        for i in range(2):
            x = (i - 0.5)*0.5
            yield "termination", box(x, sign*0.7625, 0, 0.25, 0.275, .015).val()
    yield "ceramic", box(0, 0, .015, w, d, .185).edges("|Z").fillet(.023).val()
    body = box(0, 0, .20, w, d, h-.2).edges("|Z").fillet(.023).edges(">Z").fillet(.025)
    dot = cq.Workplane("XY", origin=(-w*.366, d*.37, h-.01)).circle(.09).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
