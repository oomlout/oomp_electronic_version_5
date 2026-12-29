"""ams TMF8801 DS000648 v10-00, Fig. 124. Tx left, pin one lower left."""
PART = "electronic_ic_sensor_time_of_flight_distance_olga_12_ams_tmf8801_1b"
PACKAGE = "tmf8801_olga12"
PAGE = 66
BOUNDS = [3.6, 2.2, 1.]
MATERIALS = {"substrate": ("plastic", [.062, .052, .048], .48),
             "coating": ("plastic", [.028, .027, .036], .39),
             "lens": ("lens", [.068, .043, .067], .13),
             "pin_indicator": ("plastic", [.011, .013, .014], .48),
             "termination": ("metal", [.78, .49, .16], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for i in range(6):
        for y in (-.7375, .7375):
            x = .6*i-1.5
            land = box(x, y, 0, .35, .575, .022)
            if i == 0 and y < 0:
                land = land.edges("|Z and >X and >Y").chamfer(.2)
            yield "termination", land.val()
    yield "substrate", box(0, 0, .022, 3.6, 2.2, .178).val()
    shell = box(0, 0, .2, 3.6, 2.2, .8).edges("|Z").fillet(.035).edges(">Z").fillet(.02)
    tx = cq.Workplane("XY", origin=(-1.204, 0, .67)).circle(.424).extrude(.4)
    tx = tx.intersect(box(-1.189, 0, .65, .61, 1, .5))
    rx = cq.Workplane("XY", origin=(.742, 0, .67)).circle(.48).extrude(.4)
    dot = cq.Workplane("XY", origin=(-.55, -.72, .95)).circle(.18)
    yield "coating", shell.cut(tx).cut(rx).cut(dot.extrude(.10)).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.55, -.72, .95)).circle(.18).extrude(.005).val()
    yield "lens", box(-1.204, 0, .67, .48, .58, .095).edges("|Z").fillet(.09).val()
    yield "lens", cq.Workplane("XY", origin=(.742, 0, .67)).circle(.31).extrude(.20).edges(">Z").fillet(.17).val()
