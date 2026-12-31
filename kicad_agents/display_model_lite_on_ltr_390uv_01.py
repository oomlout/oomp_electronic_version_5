"""LTR-390UV-01 display model. Lite-On DS86-2015-0004, LTR-390UV-01. PDF p. 3 outline, p. 5 pin map, p. 6 ratings, pp. 31–32 land and stencil."""
PART = "electronic_ic_sensor_ambient_light_uv_chipled_6_lite_on_ltr_390uv_01"
PACKAGE = "lite_on_ltr_390uv_01"
BOUNDS = [2.0, 2.0, 0.7]
PAGE = 3
MATERIALS = {"coating": ("plastic", [.76, .71, .64], .48),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)
MATERIALS["optics"] = ("lens", [.62, .53, .42], .19)
MATERIALS["die"] = ("metal", [.24, .16, .09], .29)
MATERIALS["detector"] = ("metal", [.014, .013, .021], .15)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    yield "coating", box(0, 0, .015, 2., 2., .285, .023)
    yield "optics", box(0, 0, .30, 2., 2., .39, .032)
    yield "die", box(0, 0, .685, 1.07, 1.25, .011, .004)
    yield "detector", box(0, 0.39, .695, 0.28, 0.28, .005, .002)
    yield "pin_indicator", box(-.842, .78, .687, .22, .32, .012, .005)
    for side in (-1, 1):
        for y in (-0.65, 0, 0.65):
            yield "termination", box(0.775*side, y, 0, 0.4, 0.3, .04, .005)
