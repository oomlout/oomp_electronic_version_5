"""WCH CH552P manual 1H, section 19.2. Pin one upper left."""
PART = "electronic_ic_microcontroller_8051_usb_qfn_16_wch_ch552p"
PACKAGE = "ch552p"
BOUNDS = [3, 3, 0.75]
PAGE = 51
MARKING = dict(policy="verified_literal", text="552P", physical_aspect=True,
               maximum_width_mm=1.15, maximum_height_mm=.40, rotation_degrees=270, offset_x_mm=.58, offset_y_mm=.37)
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
    side, pitch, width, length = 4, 0.5, 0.25, 0.4
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                land = box(x, y, 0, w, d, .15).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    yield "termination", (cq.Workplane("XY").polyline([(-.85, -.85), (.85, -.85), (.85, .85),
                                                (-.62, .85), (-.85, .62)]).close().extrude(.02).val())
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
