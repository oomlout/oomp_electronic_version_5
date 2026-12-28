"""ST DS13510, figure 33. Top view, pin one at upper left."""
PART = "electronic_ic_sensor_imu_6_axis_lga_14_stmicroelectronics_lsm6dsv16xtr"
PACKAGE = "lsm6dsv16xtr"
BOUNDS = [3, 2.5, 0.86]
PAGE = 175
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
            yield "termination", box(sign*1.1625, y, 0, 0.475, 0.25, .015).val()
        for i in range(3):
            x = (i - 1)*0.5
            yield "termination", box(x, sign*0.9125, 0, 0.25, 0.475, .015).val()
    yield "ceramic", box(0, 0, .015, w, d, .185).edges("|Z").fillet(.023).val()
    body = box(0, 0, .20, w, d, h-.2).edges("|Z").fillet(.023).edges(">Z").fillet(.025)
    dot = cq.Workplane("XY", origin=(-w*.366, d*.37, h-.01)).circle(.09).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
