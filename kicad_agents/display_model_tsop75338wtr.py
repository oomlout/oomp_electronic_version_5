"""TSOP75338WTR. Rear marking faces -Y and optical window +Y in side-view assembly."""
PART = "electronic_ic_sensor_infrared_receiver_heimdall_4_vishay_tsop75338wtr"
PACKAGE = "tsop75338wtr"
BOUNDS = [6.6, 2.35, 3.0]
PAGE = 7
MATERIALS = {
    "coating": ("plastic", [.012, .009, .015], .25),
    "termination": ("metal", [.74, .71, .68], .32),
    "legend": ("plastic", [.48, .46, .42], .40),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, .02, .04, 6.55, 2.31, 2.96).edges().chamfer(.065)
    body = body.cut(box(0, -1.09, .01, 5.16, .52, 2.20))
    body = body.cut(box(0, 0, -.01, 5.16, 2.5, .38))
    body = body.union(box(0, -.23, .37, 6.60, .065, 2.63))
    for i in range(4):
        x = (1.5 - i) * 1.27
        pin = box(x, -.675, 0, .5, 1, .17)
        pin = pin.union(box(x, -1.09, .15, .5, .17, 1.05))
        pin = pin.union(box(x, -.95, 1.04, .5, .45, .16))
        pin = pin.edges("|X and <Y").fillet(.067)
        body = body.cut(pin)
        yield "termination", pin.val()
    yield "coating", body.val()
    # 80121 p. 4. Only the invariant type and carrier digits.
    face = cq.Workplane("XZ", origin=(-1.47, -1.132, 2.56))
    yield "legend", face.text("7538", .69, .014, font="Arial", combine=False).val()
