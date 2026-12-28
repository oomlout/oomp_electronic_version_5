"""NXP SOT1581-2, 98ASA00525D Rev A. Pin one upper left."""
PART = "electronic_ic_microcontroller_kinetis_kl02_huqfn_16_nxp_mkl02z32vfg4"
PACKAGE = "mkl02z32vfg4"
BOUNDS = [3, 3, 0.65]
PAGE = 42
MARKING = dict(policy="verified_literal", text="M2T5", physical_aspect=True,
               maximum_width_mm=1.92, maximum_height_mm=.51)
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
    side, pitch, width, length = 4, 0.5, 0.24, 0.35
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                land = box(x, y, 0, w, d, .15).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    yield "termination", box(0, 0, 0, 1.9, 1.9, .02).edges("|Z").fillet(.03).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
