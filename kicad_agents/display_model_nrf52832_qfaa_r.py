"""Nordic nRF52832 v1.4, Fig. 163. DEC1 upper left."""
PART = "electronic_ic_microcontroller_arm_cortex_m4f_qfn_48_ep_nordic_semiconductor_nrf52832_qfaa_r"
PACKAGE = "nrf52832_qfaa_r"
BOUNDS = [6., 6., .85]
PAGE = 542
MARKING = dict(policy="verified_literal", text="N52832\nQFAA", physical_aspect=True,
               maximum_width_mm=3.65, maximum_height_mm=1.51, offset_y_mm=.48)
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
    side, pitch, width, length = 12, .4, .20, .40
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                land = box(x, y, 0, w, d, .15).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    yield "termination", box(0, 0, 0, 4.6, 4.6, .02).edges("|Z").fillet(.03).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
