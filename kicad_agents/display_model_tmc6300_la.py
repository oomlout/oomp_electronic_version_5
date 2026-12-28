"""TMC6300 Rev 1.07 pp. 18–19. Pin one upper left."""
PART = "electronic_ic_driver_motor_3_phase_bldc_qfn_20_trinamic_tmc6300_la"
PACKAGE = "tmc6300_la"
BOUNDS = [3, 3, 0.85]
PAGE = 19
MARKING = dict(policy="verified_literal", text="6300", physical_aspect=True,
               maximum_width_mm=1.41, maximum_height_mm=.46)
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
    side, pitch, width, length = 5, 0.4, 0.2, 0.4
    body = box(0, 0, .035, size, size, height-.035).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                land = box(x, y, 0, w, d, .15).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    yield "termination", box(0, 0, 0, 1.7, 1.7, .035).edges("|Z").fillet(.03).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
