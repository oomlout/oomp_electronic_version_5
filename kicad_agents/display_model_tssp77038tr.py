"""Vishay 6.550-5297.01-4. Front of side-view receiver faces negative Y."""
PART = "electronic_ic_sensor_infrared_proximity_heimdall_4_vishay_tssp77038tr"
PACKAGE = "tssp77038tr"
BOUNDS = [6.6, 3.2, 3.0]
PAGE = 5
MATERIALS = {
    "coating": ("plastic", [.012, .008, .014], .28),
    "lens": ("plastic", [.022, .011, .021], .13),
    "termination": ("metal", [.74, .71, .68], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, .35, .2, 6.6, 2.5, 2.8).edges().chamfer(.075)
    for i in range(4):
        x = (i-1.5)*1.27
        leg = box(x, 1.1, 0, .5, 1, .18).union(box(x, 1.51, .18, .5, .18, 1.02))
        leg = leg.union(box(x, 1.26, 1.2, .5, .68, .16))
        yield "termination", leg.val()
        body = body.cut(leg)
    yield "coating", body.val()
    for sign in (-1, 1):
        x = sign*1.7
        dome = cq.Workplane("XY", origin=(x, -.3, 1.8)).sphere(1.3)
        yield "lens", dome.intersect(box(x+sign*.4, -1.30, .56, 2, .80, 2.44)).val()
