"""Bosch BMA456 BST-BMA456-DS000-09 §8.1. Top index per §8 marking table."""
PART = "electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma456"
PACKAGE = "bma456_lga12"
PAGE = 92
BOUNDS = [2., 2., .65]
MATERIALS = {
    "coating": ("plastic", [.032, .029, .047], .48),
    "substrate": ("plastic", [.046, .041, .043], .43),
    "termination": ("metal", [.79, .57, .22], .30),
    "index": ("plastic", [.48, .46, .43], .45),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for y in (-.75, -.25, .25, .75):
            yield "termination", box(sign*.755, y, 0, .29, .28, .019).val()
        for x in (-.25, .25):
            yield "termination", box(x, sign*.75, 0, .28, .29, .019).val()
    yield "substrate", box(0, 0, .019, 2, 2, .081).val()
    body = box(0, 0, .1, 2, 2, .55).edges("|Z").fillet(.012).edges(">Z").fillet(.009)
    dot = cq.Workplane("XY", origin=(-.57, .62, .648)).circle(.135)
    yield "coating", body.cut(dot.extrude(.005)).val()
    yield "index", cq.Workplane("XY", origin=(-.57, .62, .648)).circle(.135).extrude(.002).val()
