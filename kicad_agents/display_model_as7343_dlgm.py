"""AS7343 DS001046 v5-00 fig. 67. Aperture towards pins 1 and 8."""
PART = "electronic_ic_sensor_spectral_14_channel_olga_8_ams_osram_as7343_dlgm"
PACKAGE = "as7343_dlgm"
BOUNDS = [2., 3.1, 1.]
PAGE = 52
MATERIALS = {
    "ceramic": ("plastic", [.046, .045, .049], .46),
    "coating": ("plastic", [.083, .088, .106], .47),
    "termination": ("metal", [.72, .63, .43], .34),
    "sensor": ("metal", [.015, .019, .029], .19),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for y in (-1.2, -.4, .4, 1.2):
            pad = box(sign*.638, y, 0, .575, .488, .02)
            if sign == -1 and y == 1.2:
                pad = pad.edges("|Z and >X and <Y").chamfer(.25)
            yield "termination", pad.val()
    yield "ceramic", box(0, 0, .02, 2., 3.1, .18).val()
    cap = box(0, 0, .20, 2., 3.1, .80).edges("|Z").fillet(.019).edges(">Z").fillet(.013)
    hole = cq.Workplane("XY", origin=(0, .609, .52)).circle(.45).extrude(.50)
    yield "coating", cap.cut(hole).val()
    yield "sensor", cq.Workplane("XY", origin=(0, .609, .52)).circle(.449).extrude(.018).val()
