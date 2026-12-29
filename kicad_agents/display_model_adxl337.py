"""Analog Devices CP-16-28, ADXL337 Rev. 0 Figs. 2 and 27."""
PART = "electronic_ic_sensor_accelerometer_lfcsp_16_ep_analog_devices_adxl337bcpz_rl"
PACKAGE = "lfcsp_cp_16_28"
BOUNDS = [3., 3., 1.45]
PAGE = 14
MARKING = dict(policy="verified_literal", text="Y3U", physical_aspect=True,
               maximum_width_mm=1.30, maximum_height_mm=.46, offset_x_mm=.38, offset_y_mm=.35)
INK = ("plastic", [.53, .51, .48], .46)
MATERIALS = {
    "coating": ("plastic", [.021, .020, .023], .47),
    "termination": ("metal", [.73, .71, .67], .32),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq
    body = cq.Workplane("XY", origin=(0, 0, .02)).rect(3, 3).extrude(1.43)
    body = body.edges("|Z").fillet(.055).edges(">Z").fillet(.045)
    frame = [cq.Workplane("XY").polyline([(-.8, -.8), (.8, -.8), (.8, .8), (-.55, .8), (-.8, .55)]).close().extrude(.152).val()]
    for axis in (-1, 1):
        for index in range(-2, 2):
            x, y = 1.3 * axis, .5 * index + .25
            frame.append(cq.Workplane("XY", origin=(x, y, 0)).rect(.4, .25).extrude(.152).val())
            frame.append(cq.Workplane("XY", origin=(y, x, 0)).rect(.25, .4).extrude(.152).val())
    dot = cq.Workplane("XY", origin=(-1.08, 1.08, 1.43)).circle(.105).extrude(.02)
    yield "coating", body.cut(cq.Compound.makeCompound(frame)).cut(dot).val()
    yield "pin_indicator", dot.val()
    for pad in frame:
        yield "termination", pad
