"""EPCOS T5400 preliminary v1.5 p. 2, underside vent."""
PART = "electronic_ic_sensor_pressure_barometric_lga_8_epcos_b39000t5400p810"
PACKAGE = "t5400_lga8"
BOUNDS = [2.78, 2.23, .67]
PAGE = 2
MARKING = dict(policy="illustrative_literal", text="EPCOS\nT5400",
               maximum_width_mm=1.54, maximum_height_mm=.65, offset_y_mm=.27)
INK = ("plastic", [.57, .57, .57], .46)
MATERIALS = {
    "coating": ("metal", [.15, .15, .17], .36),
    "ceramic": ("plastic", [.12, .05, .04], .43),
    "termination": ("metal", [.74, .52, .24], .34),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0, 0, .26)).box(2.78, 2.23, .48)
    yield "ceramic", body.edges("|Z").fillet(.025).cut(
        cq.Workplane("XY", origin=(.54, 0, 0)).circle(.05).extrude(.5)).val()
    yield "coating", cq.Workplane("XY", origin=(0, 0, .5845)).box(2.76, 2.21, .169).edges().fillet(.022).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.83, -.52, .669)).circle(.16).extrude(.001).val()
    for x in (-1.065, -.355, .355, 1.065):
        for y in (-.75, .75):
            first = x == -1.065 and y < 0
            land = cq.Workplane("XY", origin=(x, -.625 if first else y, .01))
            yield "termination", land.box(.42, .80 if first else .55, .02).val()
