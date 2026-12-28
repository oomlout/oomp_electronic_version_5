"""Sensirion SHT30-DIS-B2.5KS open cavity, fixed portions of the two laser lines."""
PART = "electronic_ic_sensor_humidity_temperature_dfn_8_sensirion_sht30_dis_b2_5ks"
PACKAGE = "sht30_dis_b2_5ks"
BOUNDS = [2.5, 2.5, .9]
PAGE = 16
MARKING = dict(policy="verified_literal", text="SHT30\nDI", physical_aspect=True,
               maximum_width_mm=1.45, maximum_height_mm=.72,
               text_regions_mm=[["SHT30", .105, .933, 1.44, .252], ["DI", -.595, -.94, .49, .25]])
INK = ("plastic", [.55, .56, .53], .47)
MATERIALS = {
    "coating": ("plastic", [.027, .028, .029], .48),
    "termination": ("metal", [.79, .64, .34], .35),
    "sensor": ("metal", [.101, .053, .035], .22),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, d, h = BOUNDS
    radius = .640
    body = box(0, 0, .012, w, d, h-.012).edges("|Z").fillet(.028)
    hole = cq.Workplane("XY", origin=(0, 0, h*.53)).circle(radius).extrude(h)
    yield "coating", body.cut(hole).edges(">Z").fillet(.013).val()
    yield "sensor", box(0, 0, h*.53, 1.3*radius, 1.2*radius, .018).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.909, .933, h-.003)).circle(.12).extrude(.003).val()
    for sign in (-1, 1):
        for y in (-.75, -.25, .25, .75):
            contact = box(sign*1.075, y, 0, .35, .25, .20)
            yield "termination", contact.edges("|Z").edges("<X" if sign > 0 else ">X").fillet(.07).val()
    centre = box(0, 0, 0, 1.1, 1.8, .065).edges("|Z").edges("<X").edges(">Y").chamfer(.3)
    yield "termination", centre.val()
