"""BMP183 Nominal display model in millimetres."""
PART = "electronic_ic_sensor_pressure_lga_7_bosch_sensortec_bmp183"
PACKAGE = "bmp183"
BOUNDS = [3.8, 3.6, 0.93]
PAGE = 25
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("metal", [.72, .70, .66], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for x in (-1.5, 0, 1.5):
            yield "termination", box(x, sign*1.45, 0, .6, .5, .02).val()
    yield "termination", box(-1.55, 0, 0, .5, .6, .02).val()
    w, d, h = BOUNDS
    base = 0.2
    yield "substrate", box(0, 0, .02, w, d, base-.02).edges("|Z").fillet(.035).val()
    rim = box(0, 0, base, 3.55, 3.35, .07).edges("|Z").fillet(.17)
    yield "coating", rim.val()
    cap = box(0, 0, base+.07, 3.05, 2.85, h-base-.07).edges("|Z").fillet(.25)
    cap = cap.edges(">Z").fillet(.105)
    port = cq.Workplane("XY", origin=(.675, .95, 0)).circle(0.25).extrude(1)
    cap = cap.cut(port)
    yield "coating", cap.val()
