"""Sensirion SHT40 bare DFN, figs. 15 and 18."""
PART = "electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_sht40_ad1b_r2"
PACKAGE = "sht40_dfn4"
BOUNDS = [1.5, 1.5, .54]
PAGE = 15
MARKING = dict(policy="verified_literal", text="SH40\nAD1",
               maximum_width_mm=.81, maximum_height_mm=.22,
               text_regions_mm=[["SH40", .09, .51, .78, .21], ["AD1", -.31, -.51, .58, .21]])
INK = ("plastic", [.29, .29, .28], .52)
MATERIALS = {
    "coating": ("plastic", [.025, .024, .026], .45),
    "termination": ("metal", [.65, .61, .50], .32),
    "pin_indicator": INK,
    "sensor": ("metal", [.085, .069, .09], .25),
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0, 0, .02)).box(1.5, 1.5, .519, centered=(True, True, False))
    body = body.edges().fillet(.012).faces(">Z").workplane().cboreHole(.42, .6, .085, depth=.29)
    for x in (-.6, .6):
        for y in (-.4, .4):
            body = body.cut(cq.Workplane("XY", origin=(x, y, .1)).box(.3, .3, .2))
    yield "coating", body.val()
    yield "sensor", cq.Workplane("XY", origin=(0, 0, .249)).circle(.21).extrude(.01).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.51, .51, .539)).circle(.106).extrude(.001).val()
    yield "termination", cq.Workplane("XY", origin=(0, 0, .01)).box(.4, 1, .02).val()
    for x in (-.6, .6):
        for y in (-.4, .4):
            yield "termination", cq.Workplane("XY", origin=(x, y, .1)).box(.3, .3, .2).val()
