"""TMP006AIYZFR Nominal display model in millimetres."""
PART = "electronic_ic_sensor_infrared_temperature_dsbga_8_texas_instruments_tmp006aiyzfr"
PACKAGE = "tmp006aiyzfr"
BOUNDS = [1.536, 1.536, 0.625]
PAGE = 33
MARKING = dict(policy="verified_literal", text="TMP006", physical_aspect=True,
               maximum_width_mm=1.02, maximum_height_mm=.226)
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
    base = 0.205
    r = 0.15
    yield "substrate", box(0, 0, base, w, d, .065).val()
    body = box(0, 0, base+.065, w, d, h-base-.065).edges("|Z").fillet(.022)
    index = cq.Workplane("XY", origin=(-w*.37, d*.37, h-.006)).circle(w*.042).extrude(.006)
    yield "coating", body.cut(index).val()
    yield "pin_indicator", index.val()
    ball = cq.Workplane("XY", origin=(0, 0, r)).sphere(r)
    cap = ball.intersect(box(0, 0, 0, r*3, r*3, base)).val()
    for x, y in [(x, y) for x in (-.5, 0, .5) for y in (-.5, 0, .5) if x or y]:
        yield "termination", cap.translate((x, y, 0))
