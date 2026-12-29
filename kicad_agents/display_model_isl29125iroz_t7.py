"""ISL29125 opto-DFN. Top view, pin one upper left. FN8424 pp. 15 and 17."""
PART = "electronic_ic_sensor_rgb_light_odfn_6_renesas_isl29125iroz_t7"
PACKAGE = "isl29125iroz_t7"
BOUNDS = [1.65, 1.65, .70]
PAGE = 17
MATERIALS = {
    "coating": ("plastic", [.030, .016, .012], .36),
    "termination": ("metal", [.73, .73, .70], .28),
    "die": ("metal", [.15, .079, .025], .38),
    "sensor": ("metal", [.012, .015, .022], .34),
    "window": ("lens", [.048, .034, .008], .12),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, height):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, height, centered=(True, True, False))

    body = box(0, 0, .015, 1.65, 1.65, .185).edges("|Z").fillet(.015)
    for side in (-1, 1):
        for y in (-.50, 0, .50):
            if side == -1 and y == .50:
                points = [(-.825, .375), (-.275, .375), (-.275, .505),
                          (-.395, .625), (-.825, .625)]
                land = cq.Workplane("XY").polyline(points).close().extrude(.20)
            else:
                land = box(side*.625, y, 0, .40, .25, .20)
            body = body.cut(land)
            yield "termination", land.val()
    yield "coating", body.val()
    die = box(0, 0, .20, .90, 1.32, .155)
    # Figure 16 shows the optical array displaced 0.04 mm below the package centre.
    active = box(.01, -.04, .34, .48, .49, .015)
    yield "die", die.cut(active).val()
    yield "sensor", active.val()
    lens = box(0, 0, .20, 1.65, 1.65, .50).edges("|Z").fillet(.015).edges(">Z").fillet(.014)
    yield "window", lens.cut(die).val()
