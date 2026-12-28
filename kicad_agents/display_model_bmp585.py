"""Bosch BMP585 Figs. 28–30. Top view with SCX at upper left."""
PART = "electronic_ic_sensor_pressure_lga_8_bosch_sensortec_bmp585"
PACKAGE = "bmp585"
BOUNDS = [3.25, 3.25, 1.86]
PAGE = 63
MATERIALS = {
    "substrate": ("plastic", [.018, .024, .022], .46),
    "termination": ("metal", [.82, .59, .23], .32),
    "coating": ("metal", [.72, .70, .66], .24),
    "pin_indicator": ("metal", [.84, .64, .26], .32),
    "gel": ("plastic", [.19, .20, .18], .15),
    "mask": ("plastic", [.10, .12, .08], .54),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "substrate", box(0, 0, .02, 3.25, 3.25, .32).edges("|Z").fillet(.025).val()
    for sign in (-1, 1):
        for y in (-1.1, 0, 1.1):
            yield "termination", box(sign*1.225, y, 0, .55, .8, .02).val()
        yield "termination", box(0, sign*1.225, 0, .80, .55, .02).val()
    mask = box(0, 0, .01, 1.07, 1.06, .01)
    yield "mask", mask.edges("|Z and <X and >Y").chamfer(.22).val()
    dot = cq.Workplane("XY", origin=(-1.32, 1.32, .34)).circle(.1375).extrude(.006)
    yield "pin_indicator", dot.val()
    rim = (cq.Workplane("XZ").polyline([(1.10, .34), (1.525, .34), (1.525, .68),
            (1.325, .68), (1.325, 1.48), (1.525, 1.48), (1.525, 1.86), (1.10, 1.86)])
            .close().revolve(360, (0, 0), (0, 1)).edges("%Circle").fillet(.035))
    yield "coating", rim.val()
    cavity = cq.Workplane("XY", origin=(0, 0, 2.98)).sphere(1.75)
    gel = cq.Workplane("XY", origin=(0, 0, .34)).circle(1.10).extrude(1.65).cut(cavity)
    yield "gel", gel.val()
