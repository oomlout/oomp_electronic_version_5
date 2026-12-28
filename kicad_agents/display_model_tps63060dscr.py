"""TPS63060DSCR Pin one upper left."""
PART = "electronic_ic_power_management_buck_boost_pwson_10_ep_texas_instruments_tps63060dscr"
PACKAGE = "tps63060dscr"
BOUNDS = [3, 3, 0.8]
PAGE = 23
MARKING = dict(policy="verified_literal", text="QUJ", physical_aspect=True,
               maximum_width_mm=1.25,maximum_height_mm=.48,rotation_degrees=270)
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
    lands = [(s*1.30, (i-2)*.5, .40, .24) for i in range(5) for s in (-1,1)]
    lands.append((0,0,1.70,2.15))
    lands.extend((x, s*1.2875, .2, .425) for x in (-.6,-.2,.2,.6) for s in (-1,1))
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
