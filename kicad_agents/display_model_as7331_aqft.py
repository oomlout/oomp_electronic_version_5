"""AS7331 Fig. 59. Index at the upper left. No trace characters."""
PART = "electronic_ic_sensor_ultraviolet_olga_16_ams_osram_as7331_aqft"
PACKAGE = "as7331_aqft"
BOUNDS = [2.6, 3.65, 1.09]
PAGE = 65
MATERIALS = {
    "substrate": ("plastic", [.022, .21, .042], .46),
    "termination": ("metal", [.78, .66, .38], .34),
    "coating": ("metal", [.43, .41, .39], .48),
    "pin_indicator": ("metal", [.18, .17, .16], .57),
    "cavity": ("plastic", [.009, .009, .012], .32),
    "sensor": ("metal", [.051, .123, .17], .21),
    "filter": ("metal", [.104, .057, .139], .24),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for u in (-.75, -.25, .25, .75):
        for sign in (-1, 1):
            yield "termination", box(u, sign*1.575, 0, .30, .30, .04).val()
            yield "termination", box(sign*1.05, u, 0, .30, .30, .04).val()
    yield "substrate", box(0, 0, .04, 2.6, 3.65, .17).val()
    lid = box(0, 0, .21, 2.6, 3.65, .88).edges(">Z").fillet(.035)
    aperture = box(0, 0, .91, .95, .95, .21).edges("|Z").fillet(.12)
    index = cq.Workplane("XY", origin=(-1, 1.53, 1.08)).circle(.10).extrude(.01)
    yield "coating", lid.cut(aperture).cut(index).val()
    yield "pin_indicator", index.val()
    yield "cavity", box(0, 0, .91, .95, .95, .013).edges("|Z").fillet(.12).val()
    for x in (-.175, .175):
        yield "sensor", box(x, .175, .923, .33, .33, .006).val()
    yield "filter", box(0, -.175, .923, .68, .33, .006).val()
