"""TI RSW0010A. Pin one upper left."""
PART = "electronic_ic_interface_usb_switch_uqfn_10_texas_instruments_ts3usb30rswr"
PACKAGE = "ts3usb30rswr"
BOUNDS = [1.4, 1.8, 0.5]
PAGE = 18
MARKING = dict(policy="verified_literal", text="L67", physical_aspect=True,
               maximum_width_mm=.92, maximum_height_mm=.39)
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

    size, depth, height = BOUNDS
    body = box(0, 0, .02, size, depth, height-.02).edges("|Z").fillet(.036).edges(">Z").fillet(.025)
    lands = [(-.45, .2, .50, .20), (-.50, -.2, .40, .20),
             (.50, -.2, .40, .20), (.50, .2, .40, .20)]
    lands += [(x, y, .20, .40) for x in (-.4, 0, .4) for y in (-.7, .7)]
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
