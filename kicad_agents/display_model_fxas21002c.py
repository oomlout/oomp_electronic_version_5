"""FXAS21002C. Pin one upper left."""
PART = "electronic_ic_sensor_gyroscope_qfn_24_nxp_fxas21002c"
PACKAGE = "fxas21002c"
BOUNDS = [4, 4, 1]
PAGE = 52
MARKING = dict(policy="verified_literal", text="263\nF2102", physical_aspect=True,
               maximum_width_mm=2.18, maximum_height_mm=1.12, rotation_degrees=270, offset_x_mm=-.34)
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
        lands.extend((sign*1.6875, (i-3)*.5, 0.625, .24) for i in range(7))
        lands.extend(((i-2)*.5, sign*1.6875, .24, 0.625) for i in range(5))
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
