"""NXP CASE 1536-04, EP tie AGND, nominal dimensions. Pin one upper left."""
PART = "electronic_ic_driver_dc_motor_pqfn_32_nxp_semiconductors_mc33926pnbr2"
PACKAGE = "mc33926pnbr2"
BOUNDS = [8, 8, 2.1]
PAGE = 19
MARKING = dict(policy="verified_literal", text="MC33926", physical_aspect=True,
               maximum_width_mm=5.05, maximum_height_mm=.74, offset_x_mm=.76, rotation_degrees=270)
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
    side, pitch, width, length = 7, 0.8, 0.54, 1.05
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                land = box(x, y, 0, w, d, .15).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    for x in (-3.475, 3.475):
        for y in (-3.475, 3.475):
            corner = box(x, y, 0, 1.05, 1.05, .15).edges("|Z").fillet(.043)
            body = body.cut(corner)
            yield "termination", corner.val()
    ep = cq.Workplane("XY").polyline([(-2.5,2),(-2,2.5),(2.5,2.5),(2.5,-2.5),(-2.5,-2.5)]).close()
    yield "termination", ep.extrude(.02).val()
    dot = cq.Workplane("XY", origin=(-2.67, 2.67, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
