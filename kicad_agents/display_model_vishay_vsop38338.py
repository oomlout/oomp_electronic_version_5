"""Vishay 82443 p. 4 top view. Label only the fixed 3338 line."""
PART = "electronic_ic_sensor_infrared_preamplifier_qfn_8_vishay_vsop38338"
PACKAGE = "vishay_vsop38338"
BOUNDS = [2., 2., .76]
PAGE = 4
MARKING = dict(policy="verified_literal", text="3338", maximum_width_mm=.61,
               maximum_height_mm=.16, offset_x_mm=-.32, offset_y_mm=.29,
               physical_aspect=True)
MATERIALS = {
    "coating": ("plastic", [.034, .031, .032], .57),
    "termination": ("metal", [.70, .68, .65], .30),
}


def solids():
    import cadquery as cq
    # Pins 1 to 4 from lower left, with chamfer in the pin 1 quadrant.
    shell = cq.Workplane("XY").box(2., 2., .74).translate((0, 0, .39))
    dot = cq.Workplane("XY", origin=(-.71, -.71, .724)).circle(.125).extrude(.12)
    shell = shell.edges().fillet(.022).cut(dot)
    ep = [(-.8, -.2), (-.55, -.45), (.8, -.45), (.8, .45), (-.8, .45)]
    yield "termination", cq.Workplane("XY").polyline(ep).close().extrude(.02).val()
    for x in (-.75, -.25, .25, .75):
        for sign in (-1, 1):
            pin = cq.Workplane("XY").box(.25, .30, .20).translate((x, sign * .85, .1))
            pin = pin.edges("|Z").fillet(.018)
            shell = shell.cut(pin)
            yield "termination", pin.val()
    yield "coating", shell.val()
