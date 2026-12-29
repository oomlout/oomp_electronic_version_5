"""MAX44009. Fig. 9 in the top view, with pin 1 at upper left."""
PART = "electronic_ic_sensor_ambient_light_utdfn_opto_6_maxim_integrated_max44009edt"
PACKAGE = "max44009edt"
BOUNDS = [2., 2., .60]
PAGE = 18
MATERIALS = {
    "coating": ("plastic", [.008, .012, .009], .27),
    "termination": ("metal", [.73, .73, .70], .28),
    "die": ("metal", [.23, .114, .022], .32),
    "sensor": ("metal", [.016, .023, .024], .3),
    "window": ("lens", [.048, .045, .008], .13),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = box(0, 0, 0, 2., 2., .25).edges("|Z").fillet(.035)
    contacts = [box(0, 0, 0, .65, 1.35, .203)]
    for side in (-1, 1):
        for y in (-.65, 0, .65):
            contacts.append(box(.85 * side, y, 0, .30, .25, .203))
    for land in contacts:
        base = base.cut(land)
        yield "termination", land.val()
    yield "coating", base.val()
    die = box(0, 0, .25, .98, 1.52, .14)
    # X spans -0.25 to +0.12 and Y spans -0.13 to +0.24 in Fig. 9.
    sensor = box(-.065, .055, .37, .37, .37, .02)
    yield "die", die.cut(sensor).val()
    yield "sensor", sensor.val()
    cover = box(0, 0, .25, 2., 2., .35).edges("|Z").fillet(.035).edges(">Z").fillet(.016)
    yield "window", cover.cut(die).val()
