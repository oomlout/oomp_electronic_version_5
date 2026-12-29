"""ST 8192208_B. Underside contacts in the component top-view frame."""
PART = "electronic_ic_sensor_accelerometer_magnetometer_lga_28_stmicroelectronics_lsm303dlmtr"
PACKAGE = "lsm303dlmtr"
BOUNDS = [5., 5., 1.]
PAGE = 36
MATERIALS = {
    "coating": ("plastic", [.021, .020, .020], .49),
    "substrate": ("plastic", [.045, .039, .033], .46),
    "termination": ("metal", [.82, .62, .28], .29),
    "pin_indicator": ("plastic", [.34, .33, .31], .44),
}


def solids():
    import cadquery as cq

    def block(z, w, h, r):
        return (cq.Workplane("XY", origin=(0, 0, z))
                .box(w, w, h, centered=(True, True, False)).edges("|Z").fillet(r))

    yield "substrate", block(.015, 5., .2, .045).val()
    cap = block(.215, 5., .785, .045).edges(">Z").fillet(.028)
    index = cq.Workplane("XY", origin=(-1.85, 1.85, .99)).circle(.112).extrude(.01)
    yield "coating", cap.cut(index).val()
    yield "pin_indicator", index.val()
    for side in (-1, 1):
        for i in range(-3, 4):
            for x, y, w, d in ((2.2 * side, .55 * i, .4, .3), (.55 * i, 2.2 * side, .3, .4)):
                yield "termination", cq.Workplane("XY", origin=(x, y, .0075)).box(w, d, .015).val()
