"""Freescale MMA7455L Rev 10, case 1977-01, page 33. Top view, +Y up."""
PART = "electronic_ic_sensor_accelerometer_lga_14_nxp_mma7455lr1"
PACKAGE = "lga_14_case_1977_01"
BOUNDS = [3., 5., 1.]
PAGE = 33
MATERIALS = {
    "coating": ("plastic", [.022, .021, .024], .45),
    "termination": ("metal", [.84, .58, .24], .32),
}


def solids():
    import cadquery as cq
    body = cq.Workplane("XY", origin=(0, 0, .02)).rect(3, 5).extrude(.98)
    body = body.edges("|Z").fillet(.034).edges(">Z").fillet(.028)
    recess = cq.Workplane("XY", origin=(-1.02, 2.02, .97)).circle(.125).extrude(.05)
    yield "coating", body.cut(recess).val()
    for side in (-1, 1):
        for y in (-2., -1.2, -.4, .4, 1.2, 2.):
            yield "termination", cq.Workplane("XY", origin=(side, y, 0)).rect(.8, .5).extrude(.02).val()
        yield "termination", cq.Workplane("XY", origin=(0, 2 * side, 0)).rect(.5, .8).extrude(.02).val()
