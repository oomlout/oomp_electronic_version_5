"""Panasonic VZ, EKMC460711 series, Rev 1.1 pp. 1 and 9. +Y toward GND and OUT."""
PART = "electronic_sensor_motion_pir_low_profile_panasonic_ekmc4607112k"
PACKAGE = "ekmc4607112k"
BOUNDS = [11., 11., 16.4]
PAGE = 1
SIDE_MARKS = ("PaPIRs", "L")
MATERIALS = {
    "coating": ("plastic", [.021, .020, .019], .36),
    "lens": ("plastic", [.033, .032, .035], .21),
    "termination": ("metal", [.71, .71, .68], .29),
    "pin_indicator": ("plastic", [.62, .61, .57], .44),
}


def solids():
    import cadquery as cq

    for x, y in ((-1.796, 1.796), (1.796, 1.796), (1.796, -1.796)):
        yield "termination", cq.Workplane("XY", origin=(x, y, 0)).circle(.225).extrude(5.5).val()

    def skirt(offset):
        return cq.Solid.makeCone(5.5 + offset, 5.2 + offset, 5.8, (0, 0, 5.5))

    # Quarter seams make the four exact silhouette extrema mesh vertices.
    quarter = cq.Solid.makeCone(5.5, 5.2, 5.8, (0, 0, 5.5), angleDegrees=90)
    for angle in (0, 90, 180, 270):
        yield "coating", quarter.rotate((0, 0, 0), (0, 0, 1), angle)
    yield "lens", cq.Solid.makeCone(4.65, 4.5, 4.1, (0, 0, 11.3))
    # One millimetre rise over the 9 mm lens aperture.
    cap = cq.Solid.makeSphere(10.625, (0, 0, 5.775))
    yield "lens", cap.intersect(cq.Solid.makeCylinder(4.5, 1.2, (0, 0, 15.4)))

    # Project the vertical side print onto the conical wall. Do not print
    # the year and lot example on p. 1 or place text across the lens.
    film = skirt(.012).cut(skirt(.002))
    for word, x, z in zip(SIDE_MARKS, (1.15, 2.55), (8.4, 6.37)):
        plane = cq.Plane(origin=(x, -3., z), xDir=(0, 0, 1), normal=(0, -1, 0))
        print_shape = cq.Workplane(plane).text(word, 1.32, 3, font="Arial", combine=False)
        letters = film.intersect(print_shape.val()).Solids()
        if len(letters) != len(word):
            raise ValueError("Check Panasonic side print and font")
        for letter in letters:
            yield "pin_indicator", letter
