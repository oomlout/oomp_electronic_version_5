"""Analog Devices CP-32-17 thick LFCSP, ADXL313 Rev D Fig. 30."""
PART = "electronic_ic_sensor_accelerometer_lfcsp_32_ep_analog_devices_adxl313wacpz_rl7"
PACKAGE = "lfcsp_cp_32_17"
BOUNDS = [5., 5., 1.45]
PAGE = 29
MARKING = dict(policy="verified_literal", text="313", physical_aspect=True,
               maximum_width_mm=1.58, maximum_height_mm=.62, offset_x_mm=.55, offset_y_mm=.18)
INK = ("plastic", [.53, .51, .48], .46)
MATERIALS = {
    "coating": ("plastic", [.021, .020, .023], .47),
    "termination": ("metal", [.73, .71, .67], .32),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq
    body = cq.Workplane("XY", origin=(0, 0, .02)).rect(5, 5).extrude(1.43)
    body = body.edges("|Z").fillet(.055).edges(">Z").fillet(.045)
    frame = [cq.Workplane("XY").rect(3.6, 3.6).extrude(.203).val()]
    for axis in (-1, 1):
        for index in range(-4, 4):
            x, y = 2.3 * axis, .5 * index + .25
            frame.append(cq.Workplane("XY", origin=(x, y, 0)).rect(.4, .25).extrude(.203).val())
            frame.append(cq.Workplane("XY", origin=(y, x, 0)).rect(.25, .4).extrude(.203).val())
    dot = cq.Workplane("XY", origin=(-1.87, 1.87, 1.43)).circle(.19).extrude(.02)
    yield "coating", body.cut(cq.Compound.makeCompound(frame)).cut(dot).val()
    yield "pin_indicator", dot.val()
    for pad in frame:
        yield "termination", pad
