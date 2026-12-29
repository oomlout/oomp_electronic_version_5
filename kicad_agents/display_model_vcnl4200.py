"""VCNL4200, Vishay 84430 p. 1 top view. Detector at +X, pin one at +X,+Y."""
PART = "electronic_ic_sensor_proximity_ambient_light_smd_10_vishay_vcnl4200"
PACKAGE = "vcnl4200_smd_10"
PAGE = 1
BOUNDS = [8., 3., 1.8]
MATERIALS = {
    "coating": ("plastic", [.012, .011, .017], .48),
    "base": ("plastic", [.026, .023, .031], .43),
    "optic": ("plastic", [.036, .026, .062], .18),
    "pin_indicator": ("plastic", [.079, .074, .087], .56),
    "termination": ("metal", [.86, .54, .17], .31),
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "base", block(0, 0, .03, 8, 3, .37).edges("|Z").fillet(.05).val()
    cap = (cq.Workplane("XY").workplane(offset=.4).rect(8, 3)
           .workplane(offset=1.4).rect(7.82, 2.82).loft().edges(">Z").fillet(.045))
    for x, radius in ((-2.55, .79), (2.35, 1.0)):
        bore = cq.Workplane("XY", origin=(x, 0, 1.08)).circle(radius).extrude(.82)
        cap = cap.cut(bore)
        lens = (cq.Workplane("XY", origin=(x, 0, 1.08)).sphere(radius*.63)
                .intersect(block(x, 0, 1.08, 2, 2, 1)).val())
        yield "optic", lens
    arrow = cq.Workplane("XY", origin=(0, 0, 1.8)).polyline(
        [(1.19, 0), (.88, .19), (.88, -.19)]).close().extrude(-.005)
    yield "coating", cap.cut(arrow).val()
    yield "pin_indicator", arrow.val()
    for i in range(5):
        for sign in (-1, 1):
            yield "termination", block((i-2)*1.7, sign*.985, 0, 1.03, .97, .03).val()
