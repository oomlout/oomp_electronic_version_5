"""FXOS8700CQR1. Pin one upper left."""
PART = "electronic_ic_sensor_accelerometer_magnetometer_qfn_16_nxp_fxos8700cqr1"
PACKAGE = "fxos8700cqr1"
BOUNDS = [3, 3, 1.2]
PAGE = 105
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": ("plastic", [.45, .43, .39], .47),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    size, depth, height = BOUNDS
    body = box(0, 0, .02, size, depth, height-.02).edges("|Z").fillet(.036).edges(">Z").fillet(.025)
    lands = []
    for sign in (-1, 1):
        lands.extend((sign*1.2165, (i-2)*.5, 0.567, .24) for i in range(5))
        lands.extend(((i-1)*.5, sign*1.2165, .24, 0.567) for i in range(3))
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
