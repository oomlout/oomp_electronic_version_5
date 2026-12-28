"""Sensirion SHT41-AD1B-R2 open cavity, fixed portions of the two laser lines."""
PART = "electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_sht41_ad1b_r2"
PACKAGE = "sht41_ad1b_r2"
BOUNDS = [1.5, 1.5, .54]
PAGE = 16
MARKING = dict(policy="verified_literal", text="SH41\nAD1", physical_aspect=True,
               maximum_width_mm=1.0, maximum_height_mm=.48,
               text_regions_mm=[["SH41", .118, .512, .74, .18], ["AD1", -.30, -.507, .53, .18]])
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
    radius = .30
    body = box(0, 0, .012, w, d, h-.012).edges("|Z").fillet(.028)
    hole = cq.Workplane("XY", origin=(0, 0, h*.53)).circle(radius).extrude(h)
    yield "coating", body.cut(hole).edges(">Z").fillet(.013).val()
    yield "sensor", box(0, 0, h*.53, 1.3*radius, 1.2*radius, .018).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.52, .512, h-.003)).circle(.086).extrude(.003).val()
    for sign in (-1, 1):
        for y in (-.4, .4):
            contact = box(sign* .60, y, 0, .3, .3, .20)
            yield "termination", contact.edges("|Z").edges("<X" if sign > 0 else ">X").fillet(.07).val()
    centre = box(0, 0, 0, .4, 1, .065).cut(cq.Workplane("XY", origin=(-.2, .25, 0)).circle(.08).extrude(.09))
    yield "termination", centre.val()
