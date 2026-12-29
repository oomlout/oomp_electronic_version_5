"""CF2081SF rev 5, p. 1. Closed 22-way CF20 with circuit 1 at front left."""
PART = "electronic_connector_fpc_0_5_mm_pitch_surface_mount_22_pin_vertical_single_sided_slide_lock_cvilux_cf20221v0r0_nh"
PACKAGE = "cf20221v0r0_nh"
BOUNDS = [17.3, 3.6, 3.9]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.82, .80, .73], .4),
             "termination": ("metal", [.68, .67, .62], .27),
             "pin_indicator": ("plastic", [.014, .014, .017], .37)}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    shell = block(0, 0, .06, 16, 2.3, 3.14).edges("|Z").fillet(.055)
    shell = shell.cut(block(0, -.1, .82, 11.7, 1.28, 2.9))
    comb = block(0, -.945, 3.2, 11.44, .41, .7)
    for i in range(22):
        x = -5.25 + .5*i
        sign = 1 if i % 2 else -1
        comb = comb.cut(block(x, -.805, 3.16, .26, .29, .8))
        yield "termination", block(x, -.727, 1, .2, .12, 2.68).edges(">Z").fillet(.04).val()
        yield "termination", block(x, sign*1.21, 0, .2, .88, .2).edges("|X").fillet(.035).val()
    for s in (-1, 1):
        shell = shell.cut(block(s*7.04, -1.15, .63, .19, .21, 2.7))
        shell = shell.cut(block(s*7.92, 0, 0, .35, 1.05, 3.3))
        yield "pin_indicator", block(s*7.79, 0, .35, .17, 1, 2.85).val()
        for edge in (-1, 1):
            yield "termination", block(s*6.25, edge*1.24, 0, .4, .82, .22).edges("|X").fillet(.04).val()
    yield "coating", shell.union(comb).val()
    top = [(-8.65, -1.15), (-5.85, -1.15), (-5.85, -.22), (5.85, -.22),
           (5.85, -1.15), (8.65, -1.15), (8.65, 1.1), (3.6, 1.95),
           (-3.6, 1.95), (-8.65, 1.1)]
    latch = cq.Workplane("XY", origin=(0, 0, 3.2)).polyline(top).close().extrude(.7)
    latch = latch.edges("|Z").fillet(.055).edges(">Z").fillet(.025)
    yield "pin_indicator", latch.union(block(0, .15, 1.52, 11.4, .74, 1.7)).val()
