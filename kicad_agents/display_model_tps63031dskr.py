"""TI DSK0010A WSON, two rows with exposed PGND. Pin one upper left."""
PART = "electronic_ic_power_management_buck_boost_converter_3_3_volt_wson_10_texas_instruments_tps63031dskr"
PACKAGE = "tps63031dskr"
BOUNDS = [2.5, 2.5, 0.75]
PAGE = 19
MARKING = dict(policy="verified_literal", text="CEF", physical_aspect=True,
               maximum_width_mm=1.03, maximum_height_mm=.32, offset_x_mm=.61, offset_y_mm=.20, rotation_degrees=270)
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
    side, pitch, width, length = 5, 0.5, 0.25, 0.4
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width),):
                land = box(x, y, 0, w, d, .20).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    yield "termination", box(0, 0, 0, 1.2, 2., .02).edges("|Z").fillet(.03).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
