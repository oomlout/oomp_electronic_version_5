"""InPlay IN100 V1.3 figures 22 and 26. Pin one upper left."""
PART = "electronic_ic_rf_ble_beacon_qfn_18_inplay_in100_q1_r_rc1i"
PACKAGE = "in100_q1_r_rc1i"
BOUNDS = [3, 3, 0.75]
PAGE = 47
MARKING = dict(policy="verified_literal", text="IN100", physical_aspect=True,
               maximum_width_mm=1.36, maximum_height_mm=.42)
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

    size, _, height = BOUNDS
    side, pitch, width, length = 7, 0.4, 0.2, 0.35
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width),):
                land = box(x, y, 0, w, d, .203).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    for y in (-1.325, 1.325):
        for x in (-.25, .25):
            land = box(x, y, 0, .2, .35, .203).edges("|Z").fillet(.017)
            body = body.cut(land)
            yield "termination", land.val()
    yield "termination", box(0, 0, 0, 1.5, 1.7, .02).edges("|Z and <X and >Y").chamfer(.3).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
