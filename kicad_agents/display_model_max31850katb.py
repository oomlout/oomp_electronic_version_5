"""MAX31850K, Maxim 21-0268 B. Bottom row leftmost is pin 1 in top view."""
PART = "electronic_ic_sensor_thermocouple_converter_type_k_tdfn_10_analog_devices_max31850katb_plus"
PACKAGE = "max31850katb"
PAGE = 24
BOUNDS = [3., 4., .75]
MARKING = dict(policy="verified_literal", text="1850K\n+", physical_aspect=True,
               maximum_width_mm=2.0, maximum_height_mm=.55,
               text_regions_mm=[["1850K", 0., 1.05, 2., .50], ["+", -.91, -1.1, .4, .4]])
INK = ("plastic", [.15, .14, .13], .5)
MATERIALS = {
    "coating": ("plastic", [.018, .016, .019], .49),
    "termination": ("metal", [.74, .72, .68], .31),
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0, 0, .025)).rect(3, 4).extrude(.725).edges(">Z").fillet(.03)
    paddle = (cq.Workplane("XY").polyline([(-1.3, -.8), (-.95, -1.15), (1.3, -1.15),
                                           (1.3, 1.15), (-1.3, 1.15)]).close().extrude(.2))
    body = body.cut(paddle)
    yield "termination", paddle.val()
    for y in (-1.8, 1.8):
        for i in range(-2, 3):
            lead = cq.Workplane("XY").center(.5*i, y).rect(.25, .4).extrude(.2)
            body = body.cut(lead)
            yield "termination", lead.val()
    yield "coating", body.val()
