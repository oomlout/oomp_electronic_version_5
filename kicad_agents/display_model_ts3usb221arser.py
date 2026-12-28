"""TI RSE0010A, 4220320/A. Pin one upper left."""
PART = "electronic_ic_interface_usb_multiplexer_uqfn_10_texas_instruments_ts3usb221arser"
PACKAGE = "ts3usb221arser"
BOUNDS = [1.5, 2, 0.55]
PAGE = 20
MARKING = dict(policy="verified_literal", text="LH7", physical_aspect=True,
               maximum_width_mm=1.02, maximum_height_mm=.4, rotation_degrees=270)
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
    lands = []
    for sign in (-1, 1):
        lands.append((0, sign*.8, .3, .4))
        for u in (-.75, -.25, .25, .75):
            lands.append((sign*.575, u, .35, .25 if abs(u) > .5 else .2))
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
