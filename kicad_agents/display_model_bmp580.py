"""BMP580 Nominal display model in millimetres."""
PART = "electronic_ic_sensor_pressure_lga_10_bosch_sensortec_bmp580"
PACKAGE = "bmp580"
BOUNDS = [2, 2, 0.8]
PAGE = 69
INK = ("plastic", [.046, .044, .043], .47)
MARKING = dict(policy="verified_literal", text="A", maximum_width_mm=.26, maximum_height_mm=.30,
               offset_x_mm=-.16, offset_y_mm=.015, physical_aspect=True)
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("metal", [.72, .70, .66], .27),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for y in (-.25, .25):
            yield "termination", box(sign*.7625, y, 0, .275, .25, .02).val()
        for x in (-.5, 0, .5):
            yield "termination", box(x, sign*.75, 0, .25, .275, .02).val()
    w, d, h = BOUNDS
    base = 0.14
    yield "substrate", box(0, 0, .02, w, d, base-.02).edges("|Z").fillet(.035).val()
    rim = box(0, 0, base, 1.85, 1.85, .07).edges("|Z").fillet(.17)
    yield "coating", rim.val()
    cap = box(0, 0, base+.07, 1.74, 1.74, h-base-.07).edges("|Z").fillet(.25)
    cap = cap.edges(">Z").fillet(.105)
    port = cq.Workplane("XY", origin=(.4, .4, 0)).circle(0.125).extrude(1)
    cap = cap.cut(port)
    dot = cq.Workplane("XY", origin=(-.28, .43, h-.008)).circle(.088).extrude(.008)
    cap = cap.cut(dot)
    yield "pin_indicator", dot.val()
    yield "coating", cap.val()
