"""SkyTraq Venus638FLPx page 8 and SparkFun GPS-11058 overhead detail."""
PART = "electronic_module_gps_skytraq_venus638flpx_l"
PACKAGE = "venus638flpx_l"
BOUNDS = [10., 10., 1.25]
PAGE = 8
MARKING = dict(policy="verified_literal", text="SKYTRAQ\nVenus638FLPx", physical_aspect=True,
               maximum_width_mm=6.93, maximum_height_mm=2.62, offset_y_mm=.86)
INK = ("plastic", [.44, .405, .357], .43)
MATERIALS = {
    "coating": ("plastic", [.019, .019, .021], .44),
    "ceramic": ("plastic", [.045, .032, .03], .43),
    "termination": ("metal", [.71, .70, .66], .29),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def plane(z, x=0., y=0.):
        return cq.Workplane("XY", origin=(x, y, z))

    yield "ceramic", plane(.015).rect(10., 10.).extrude(.185).val()
    body = plane(.2).rect(10., 10.).extrude(1.05).edges("|Z").fillet(.04)
    dot = plane(1.245, -4.23, 4.23).circle(.295).extrude(.005)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
    for i in range(-5, 6):
        for v in (-4.69, 4.69):
            yield "termination", plane(0, v, i*.8).rect(.62, .36).extrude(.015).val()
            yield "termination", plane(0, i*.8, v).rect(.36, .62).extrude(.015).val()
    for x in range(-2, 3):
        for y in range(-2, 3):
            yield "termination", plane(0, x*1.5, y*1.5).circle(.30).extrude(.015).val()
