"""ST DocID026171 Rev 7 figures 37–40. Top view with pin one at upper left."""
PART = "electronic_ic_sensor_time_of_flight_ambient_light_lga_12_stmicroelectronics_vl6180xv0nr_1"
PACKAGE = "vl6180xv0nr_1"
BOUNDS = [2.8, 4.8, 1.]
PAGE = 81
MATERIALS = {
    "substrate": ("plastic", [.022, .080, .059], .4),
    "coating": ("plastic", [.017, .019, .024], .52),
    "termination": ("metal", [.85, .65, .36], .32),
    "detector": ("metal", [.23, .092, .19], .2),
    "emitter": ("metal", [.21, .073, .054], .22),
    "recess": ("plastic", [.004, .004, .005], .43),
    "legend": ("plastic", [.46, .51, .42], .5),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for i in range(6):
            yield "termination", box(sign*1.05, 1.875-.75*i, 0, .7, .55, .018).val()
    yield "substrate", box(0, 0, .018, 2.8, 4.8, .302).val()
    plane = cq.Plane(origin=(.19, 0, .018), xDir=(0, 1, 0), normal=(0, 0, -1))
    word = cq.Workplane(plane).text("VL6180X", .40, .003, font="Arial", combine=False)
    letters = word.val().Solids()
    if len(letters) != 7:
        raise ValueError("Check underside VL6180X font")
    for letter in letters:
        yield "legend", letter
    triangle = cq.Workplane("XY", origin=(0, 0, .018)).polyline(
        [(-.53, 2.18), (-.53, 2.01), (-.36, 2.18)]).close().extrude(-.003)
    yield "legend", triangle.val()
    body = box(0, 0, .32, 2.8, 4.8, .68).edges("|Z").fillet(.019).edges(">Z").fillet(.015)
    for x, y, r, role in ((0, 1.8, .25, "emitter"), (0, -.76, .4, "detector"),
                          (0, -1.52, .15, "detector"), (0, .29, .21, "recess"),
                          (-.91, .08, .068, "recess")):
        base = cq.Workplane("XY", origin=(x, y, .86))
        body = body.cut(base.circle(r).extrude(.17))
        yield role, base.circle(r).extrude(.064).val()
    yield "coating", body.val()
