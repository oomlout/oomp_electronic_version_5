"""ams AS7262 Fig. 34. Underside legend reads with pin one at lower left."""
PART = "electronic_ic_sensor_spectral_visible_6_channel_lga_20_ams_osram_as7262_blgt"
PACKAGE = "as7262_blgt"
BOUNDS = [4.7, 4.5, 2.5]
PAGE = 36
MATERIALS = {
    "coating": ("plastic", [.013, .015, .020], .42),
    "substrate": ("plastic", [.035, .033, .04], .47),
    "termination": ("metal", [.82, .62, .35], .34),
    "lens": ("metal", [.048, .13, .29], .13),
    "legend": ("plastic", [.47, .46, .39], .46),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for i in range(5):
        u = (i-2)*.65
        for sign in (-1, 1):
            yield "termination", box(sign*2.075, u, 0, .55, .30, .03).val()
            yield "termination", box(u, sign*1.975, 0, .30, .55, .03).val()
    yield "substrate", box(0, 0, .03, 4.70, 4.50, .27).val()
    plane = cq.Plane(origin=(0, -.35, .03), xDir=(1, 0, 0), normal=(0, 0, -1))
    word = cq.Workplane(plane).text("AS7262", .48, .004, font="Arial", combine=False)
    letters = word.val().Solids()
    if len(letters) != 6:
        raise ValueError("Check underside AS7262 font")
    for letter in letters:
        yield "legend", letter
    body = box(0, 0, .30, 4.70, 4.50, 2.20).edges("|Z").fillet(.045).edges(">Z").fillet(.04)
    axis = cq.Workplane("XY", origin=(.01, .388, 2.2))
    index = box(-2.17, 2.07, 2.48, .24, .24, .03)
    yield "coating", body.cut(axis.circle(.375).extrude(.35)).cut(index).val()
    yield "lens", axis.circle(.375).extrude(.06).val()
