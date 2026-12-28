"""ST Doc ID 11932 Rev 3, figures 4 and 5. Pin one upper left."""
PART = "electronic_ic_interface_dual_sp3t_qfn_12_stmicroelectronics_stg3856qtr"
PACKAGE = "stg3856qtr"
BOUNDS = [1.4, 2.2, 0.55]
PAGE = 10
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
    for u in (-.4, 0, .4):
        for sign in (-1, 1):
            lands.extend([(sign*.5, u, .4, .2), (u, sign*.9, .2, .4)])
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
