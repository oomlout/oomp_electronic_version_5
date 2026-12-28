"""LPS35HWTR Nominal display model in millimetres."""
PART = "electronic_ic_sensor_pressure_cclga_10_stmicroelectronics_lps35hwtr"
PACKAGE = "lps35hwtr"
BOUNDS = [3.5, 3.5, 1.85]
PAGE = 44
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("metal", [.72, .70, .66], .27),
    "sensor": ("plastic", [.11, .12, .10], .25),
    "pin_indicator": ("metal", [.82, .59, .23], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, d, height = BOUNDS
    base = box(0, 0, .02, w, d, .38).edges("|Z").fillet(.12)
    yield "substrate", base.val()
    for sign in (-1, 1):
        for y in (-0.3, 0.3):
            yield "termination", box(sign*1.425, y, 0, 0.45, 0.3, .02).val()
        for x in (-.6, 0, .6):
            yield "termination", box(x, sign*1.425, 0, 0.3, 0.45, .02).val()
    dot = cq.Workplane("XY", origin=(-1.425, 0.85, .01)).circle(.14).extrude(.01)
    yield "pin_indicator", dot.val()
    lid = box(0, 0, .4, 3.42, 3.42, 1.45).edges("|Z").fillet(.16)
    lid = lid.edges(">Z").fillet(.38)
    recess = box(0, 0, 1.81, 1.7, 1.7, .1).edges("|Z").fillet(.22)
    vent = cq.Workplane("XY", origin=(0, 0, .37)).circle(.15).extrude(1.55)
    yield "coating", lid.cut(recess).cut(vent).val()
    yield "sensor", cq.Workplane("XY", origin=(0, 0, .4)).circle(.15).extrude(.6).val()
