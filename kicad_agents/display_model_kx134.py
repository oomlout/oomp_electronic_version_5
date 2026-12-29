"""KX134-1211 rev 4.0 p. 13, top face from SparkFun 134 jumper example."""
PART = "electronic_ic_sensor_accelerometer_3_axis_lga_12_kionix_kx134_1211"
PACKAGE = "kx134_lga12"
BOUNDS = [2, 2, .9]
PAGE = 13
MARKING = dict(policy="verified_literal", text="34", physical_aspect=True,
               maximum_width_mm=.86, maximum_height_mm=.54, rotation_degrees=270,
               offset_x_mm=-.40, offset_y_mm=-.18)
INK = ("plastic", [.39, .36, .30], .55)
MATERIALS = {
    "coating": ("plastic", [.035, .031, .039], .54),
    "termination": ("metal", [.74, .55, .21], .27),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def block(x, y, w, h):
        return cq.Workplane("XY", origin=(x, y, .01)).box(w, h, .02).val()

    body = cq.Workplane("XY", origin=(0, 0, .02)).box(2, 2, .879, centered=(True, True, False))
    yield "coating", body.edges().fillet(.022).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.49, .49, .899)).circle(.15).extrude(.001).val()
    for side in (-.7625, .7625):
        for pos in (-.75, -.25, .25, .75):
            yield "termination", block(side, pos, .275, .25)
        for pos in (-.25, .25):
            yield "termination", block(pos, side, .25, .275)
    yield "termination", cq.Workplane("XY").polyline([(-.4,.4),(-.225,.4),(-.4,.225)]).close().extrude(.02).val()
