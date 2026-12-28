"""Vishay Belobog 6.550-5315.01-4. Pin one lower left."""
PART = "electronic_ic_sensor_ir_presence_receiver_belobog_8_vishay_tssp57038tt1"
PACKAGE = "tssp57038tt1"
BOUNDS = [3.95, 3.95, 0.8]
PAGE = 5
MARKING = dict(policy="verified_literal", text="508", physical_aspect=True,
               maximum_width_mm=1.24, maximum_height_mm=.46,
               offset_x_mm=.98, offset_y_mm=-1.51)
INK = ("plastic", [.45, .43, .39], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": INK,
    "sensor": ("plastic", [.014, .015, .021], .19),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    size, depth, height = BOUNDS
    body = box(0, 0, .02, size, depth, height-.02).edges("|Z").fillet(.036).edges(">Z").fillet(.025)
    lands = [(x, -1.70, .35, .55) for x in (-1.5, -.75, 0, .75, 1.5)]
    lands += [(x, 1.70, .35, .55) for x in (-1.5, 0, 1.5)]
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .15).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    window = box(0, .775, height-.01, 3.4, 1.90, .01).edges("|Z").fillet(.21)
    body = body.cut(window)
    yield "sensor", window.val()
    dot = cq.Workplane("XY", origin=(-1.50, -1.55, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
