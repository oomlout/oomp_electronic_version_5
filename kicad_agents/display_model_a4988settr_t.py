"""Allegro ET package, p. 19. Pin one upper left."""
PART = "electronic_ic_driver_stepper_motor_qfn_28_ep_allegro_microsystems_a4988settr_t"
PACKAGE = "a4988settr_t"
BOUNDS = [5, 5, 0.9]
PAGE = 19
MARKING = dict(policy="verified_literal", text="4988ET", physical_aspect=True,
               maximum_width_mm=3.13, maximum_height_mm=.52, offset_y_mm=.88)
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
    side, pitch, width, length = 7, 0.5, 0.25, 0.61
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                land = box(x, y, 0, w, d, .15).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    yield "termination", box(0, 0, 0, 3.15, 3.15, .02).edges("|Z").fillet(.03).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
