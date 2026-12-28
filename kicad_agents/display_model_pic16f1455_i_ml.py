"""Microchip C04-127B, 16-lead ML. Pin one upper left."""
PART = "electronic_ic_microcontroller_8_bit_pic_qfn_16_microchip_technology_pic16f1455_i_ml"
PACKAGE = "pic16f1455_i_ml"
BOUNDS = [4, 4, 0.9]
PAGE = 377
MARKING = dict(policy="verified_literal", text="PIC16\nF1455\nI/ML", physical_aspect=True,
               maximum_width_mm=2.17, maximum_height_mm=1.96, offset_x_mm=-.13, offset_y_mm=.30)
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
    side, pitch, width, length = 4, 0.65, 0.3, 0.4
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                land = box(x, y, 0, w, d, .20).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    yield "termination", box(0, 0, 0, 2.65, 2.65, .02).edges("|Z").fillet(.03).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
