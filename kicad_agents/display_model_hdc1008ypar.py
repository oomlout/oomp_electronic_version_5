"""HDC1008YPAR Nominal display model in millimetres."""
PART = "electronic_ic_sensor_humidity_temperature_dsbga_8_texas_instruments_hdc1008ypar"
PACKAGE = "hdc1008ypar"
BOUNDS = [1.59, 2.04, 0.675]
PAGE = 23
MARKING = dict(policy="verified_literal", text="GK", physical_aspect=True,
               maximum_width_mm=.68, maximum_height_mm=.38)
INK = ("plastic", [.48, .47, .43], .44)
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("plastic", [.021, .019, .025], .38),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, d, h = BOUNDS
    base = 0.24
    r = 0.16
    yield "substrate", box(0, 0, base, w, d, .065).val()
    body = box(0, 0, base+.065, w, d, h-base-.065).edges("|Z").fillet(.022)
    index = cq.Workplane("XY", origin=(-w*.37, d*.37, h-.006)).circle(w*.042).extrude(.006)
    yield "coating", body.cut(index).val()
    yield "pin_indicator", index.val()
    ball = cq.Workplane("XY", origin=(0, 0, r)).sphere(r)
    cap = ball.intersect(box(0, 0, 0, r*3, r*3, base)).val()
    for x, y in [(x, y) for x in (-.5, .5) for y in (-.75, -.25, .25, .75)]:
        yield "termination", cap.translate((x, y, 0))
