"""Vishay 84366 p. 10, rotated 180 degrees. Open optical rim for display."""
PART = "electronic_ic_sensor_ambient_light_oplga_6_vishay_veml6030"
PACKAGE = "veml6030"
BOUNDS = [2., 2., .87]
PAGE = 10
MATERIALS = {
    "substrate": ("plastic", [.032, .105, .069], .35),
    "termination": ("metal", [.84, .49, .11], .28),
    "detector": ("metal", [.065, .069, .104], .21),
    "rim": ("plastic", [.23, .28, .21], .14),
}


def solids():
    import cadquery as cq

    def plane(z):
        return cq.Workplane("XY", origin=(0, 0, z))

    base = plane(.035).rect(2, 2).extrude(.33)
    yield "rim", plane(.365).rect(2, 2).rect(1.93, 1.93).extrude(.505).edges(">Z").fillet(.01).val()
    yield "detector", plane(.365).rect(1.10, 1.21).extrude(.036).val()
    yield "rim", plane(.401).rect(.33, .33).rect(.30, .30).extrude(.006).val()
    for side in (-1, 1):
        for i in (-1, 0, 1):
            y = i * .65
            hole = plane(0).center(side, y).circle(.153).extrude(.37)
            base = base.cut(hole)
            pad = plane(0).center(side * .775, y).rect(.45, .4).extrude(.035)
            if side == -1 and i == 1:
                pad = pad.edges("|Z and >X and >Y").chamfer(.085)
            yield "termination", pad.cut(hole).val()
            yield "termination", plane(.365).center(side*.79, y).rect(.25, .18).extrude(.012).val()
            yield "termination", plane(.401).center(side*.40, i*.21).rect(.09, .09).extrude(.01).val()
            a = cq.Vector(side*.79, y, .377)
            b = cq.Vector(side*.40, i*.21, .411)
            mid = cq.Vector(side*.59, i*.43, .76)
            arc = cq.Edge.makeThreePointArc(a, mid, b)
            wire = cq.Workplane(cq.Plane(a, normal=arc.tangentAt(0))).circle(.009)
            yield "termination", wire.sweep(cq.Wire.assembleEdges([arc])).val()
    yield "substrate", base.val()
