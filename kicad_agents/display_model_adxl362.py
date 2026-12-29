"""Analog Devices CC-16-4, ADXL362 Rev. G, Fig. 54."""
PART = "electronic_ic_sensor_accelerometer_lga_16_analog_devices_adxl362bccz_rl7"
PACKAGE = "lga_cc_16_4"
BOUNDS = [3.25, 3., 1.06]
PAGE = 47
MARKING = dict(policy="verified_literal", text="362B", physical_aspect=True,
               maximum_width_mm=1.62, maximum_height_mm=.44, offset_x_mm=.19, offset_y_mm=.65)
MATERIALS = {
    "coating": ("plastic", [.024, .021, .026], .49),
    "substrate": ("plastic", [.037, .030, .036], .42),
    "termination": ("metal", [.77, .69, .49], .33),
    "pin_indicator": ("plastic", [.56, .53, .50], .46),
}


def solids():
    import cadquery as cq
    body = cq.Workplane("XY", origin=(0, 0, .18)).rect(3.25, 3).extrude(.88)
    body = body.edges("|Z").fillet(.04).edges(">Z").fillet(.03)
    dot = cq.Workplane("XY", origin=(-1.02, .65, 1.04)).circle(.14).extrude(.02)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
    yield "substrate", cq.Workplane("XY", origin=(0, 0, .02)).rect(3.25, 3).extrude(.16).val()
    for sign in (-1, 1):
        for i in range(-2, 3):
            pad = cq.Workplane("XY", origin=(sign * 1.2875, i * .5, 0))
            yield "termination", pad.rect(.475, .25).extrude(.02).val()
        for i in range(-1, 2):
            pad = cq.Workplane("XY", origin=(i * .5, sign * 1.275, 0))
            yield "termination", pad.rect(.25, .35).extrude(.02).val()
