"""TI RPW0010A. Pin one upper left."""
PART = "electronic_ic_power_management_ideal_diode_qfn_10_texas_instruments_lm73100rpwr"
PACKAGE = "lm73100rpwr"
BOUNDS = [2, 2, 1]
PAGE = 46
MARKING = dict(policy="verified_literal", text="2AEH", physical_aspect=True,
               maximum_width_mm=1.32, maximum_height_mm=.42)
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
    for side in (-1, 1):
        for y in (-.7, .7):
            land = box(side*.8, y, 0, .40, .30, .10).union(
                box(side*.725, y*1.25, 0, .25, .25, .10))
            body = body.cut(land)
            yield "termination", land.val()
    lands = [(x, 0, .30, 2) for x in (-.25, .25)]
    lands += [(x, y, .40, .25) for x in (-.80, .80) for y in (-.225, .225)]
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .10).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
