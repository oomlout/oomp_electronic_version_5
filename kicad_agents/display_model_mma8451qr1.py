"""Freescale MMA8451Q Rev. 8, case 2077-02. Pin one upper left."""
PART = "electronic_ic_sensor_accelerometer_qfn_16_nxp_mma8451qr1"
PACKAGE = "mma8451qr1"
BOUNDS = [3, 3, 1]
PAGE = 48
MARKING = dict(policy="verified_literal", text="8451", physical_aspect=True,
               maximum_width_mm=1.83, maximum_height_mm=.43, rotation_degrees=270)
INK = ("plastic", [.45, .43, .39], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    size, depth, height = BOUNDS
    body = box(0, 0, .02, size, depth, height-.02).edges("|Z").fillet(.036).edges(">Z").fillet(.025)
    lands = []
    for sign in (-1, 1):
        for u in (-1, -.5, 0, .5, 1):
            lands.append((1.1665*sign, u, .467, .24))
        for u in (-.5, 0, .5):
            lands.append((u, 1.1665*sign, .24, .467))
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.072)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()

