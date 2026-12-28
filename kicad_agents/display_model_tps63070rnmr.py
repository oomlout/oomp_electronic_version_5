"""TI RNM0015A VQFN-HR. Pin one upper left."""
PART = "electronic_ic_power_management_buck_boost_converter_vqfn_hr_15_texas_instruments_tps63070rnmr"
PACKAGE = "tps63070rnmr"
BOUNDS = [2.5, 3, 0.9]
PAGE = 34
MARKING = dict(policy="verified_literal", text="3070", physical_aspect=True,
               maximum_width_mm=1.46, maximum_height_mm=.4)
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
    lands = [(-1.05, y, .40, .25) for y in (-.75, -.25, .25, .75)]
    lands.append((.50, 0, 1.5, .25))
    for sign in (-1, 1):
        lands.append((.675, sign*.5, 1.15, .25))
        for x in (-.725, -.225):
            lands.append((x, sign*1.30, .25, .4))
        rail = box(.525, sign*1.175, 0, .75, .15, .14)
        for x in (.275, .775):
            rail = rail.union(box(x, sign*1.30, 0, .25, .40, .14))
        rail = rail.edges("|Z").fillet(.021)
        body = body.cut(rail)
        yield "termination", rail.val()
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
