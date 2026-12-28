"""AS7341-DLGM Nominal display model in millimetres."""
PART = "electronic_ic_sensor_spectral_olga_8_ams_as7341_dlgm"
PACKAGE = "as7341_dlgm"
BOUNDS = [2, 3.1, 1]
PAGE = 61
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("metal", [.72, .70, .66], .27),
    "sensor": ("plastic", [.019, .021, .035], .21),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for i in range(4):
            p = box(sign*.638, (i-1.5)*.8, 0, .575, .488, .025)
            if sign == -1 and i == 3:
                p = p.edges("|Z and >X and <Y").chamfer(.17)
            yield "termination", p.val()
    yield "substrate", box(0, 0, .025, 2, 3.1, .165).val()
    cap = box(0, 0, .19, 2, 3.1, .81).edges("|Z").fillet(.042)
    aperture = cq.Workplane("XY", origin=(0, .609, .19)).circle(.45).extrude(.85)
    yield "coating", cap.cut(aperture).val()
    yield "sensor", cq.Workplane("XY", origin=(0, .609, .19)).circle(.45).extrude(.65).val()
