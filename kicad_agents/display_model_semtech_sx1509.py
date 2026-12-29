"""Semtech SX1509 QFN-UT, p. 39 fig. 26. Retain only the documented laser index."""
PART = "electronic_ic_interface_io_expander_16_bit_qfn_28_semtech_sx1509iultrt"
PACKAGE = "qfn_ut_28"
BOUNDS = [4., 4., .55]
PAGE = 39
INDEX = ("plastic", [.45, .43, .39], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": INDEX,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    size, _, height = BOUNDS
    side, pitch, width, length = 7, 0.4, 0.2, 0.4
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                inner = ("<X" if sign == 1 else ">X") if w > d else ("<Y" if sign == 1 else ">Y")
                land = box(x, y, 0, w, d, .152).edges("|Z").edges(inner).fillet(.089)
                body = body.cut(land)
                yield "termination", land.val()
    paddle = box(0, 0, 0, 2.65, 2.65, .02).edges("|Z").fillet(.05)
    yield "termination", paddle.val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
