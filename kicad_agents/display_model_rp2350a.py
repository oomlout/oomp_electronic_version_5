"""Raspberry Pi RP2350A, figure 143. Marking orientation per SparkFun Thing Plus."""
PART = "electronic_ic_microcontroller_32_bit_dual_core_qfn_60_raspberry_pi_rp2350a"
PACKAGE = "qfn_60_7x7"
BOUNDS = [7., 7., .85]
PAGE = 1332
MARKING = dict(policy="verified_literal", text="RP2350A0", physical_aspect=True,
               maximum_width_mm=4.04, maximum_height_mm=.63, offset_y_mm=-1.42)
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
    side, pitch, width, length = 15, 0.4, 0.18, 0.4
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                inner = ("<X" if sign == 1 else ">X") if w > d else ("<Y" if sign == 1 else ">Y")
                land = box(x, y, 0, w, d, .203).edges("|Z").edges(inner).fillet(.089)
                body = body.cut(land)
                yield "termination", land.val()
    paddle = box(0, 0, 0, 3.4, 3.4, .02).edges("|Z").fillet(.05)
    notch = cq.Workplane("XY", origin=(-1.7, .97, -.01)).circle(.2).extrude(.05)
    yield "termination", paddle.cut(notch).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
