"""LPS33WTR Nominal display model in millimetres."""
PART = "electronic_ic_sensor_pressure_cclga_10_stmicroelectronics_lps33wtr"
PACKAGE = "lps33wtr"
BOUNDS = [3.3, 3.3, 2.9]
PAGE = 48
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
            yield "termination", box(sign*1.325, y, 0, 0.45, 0.35, .02).val()
        for x in (-.6, 0, .6):
            yield "termination", box(x, sign*1.325, 0, 0.35, 0.45, .02).val()
    dot = cq.Workplane("XY", origin=(-1.325, 1.325, .01)).circle(.14).extrude(.01)
    yield "pin_indicator", dot.val()
    flange = box(0, 0, .4, 2.98, 2.98, .67).edges("|Z").fillet(.41)
    bore = cq.Workplane("XY").circle(.8).extrude(3)
    yield "coating", flange.cut(bore).val()
    cap = (cq.Workplane("XZ").polyline([(.8, 1.07), (1.32, 1.07), (1.32, 1.55),
           (.95, 1.55), (.95, 2.75), (1.32, 2.75), (1.32, 2.9), (.8, 2.9)])
           .close().revolve(360, (0, 0), (0, 1)).edges("%Circle").fillet(.028))
    yield "coating", cap.val()
    yield "sensor", cq.Workplane("XY", origin=(0, 0, .4)).circle(.8).extrude(1.97).val()
