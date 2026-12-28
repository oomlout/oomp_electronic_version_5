"""Vishay document 84277, figure 11. Optical cutaway for display."""
PART = "electronic_ic_sensor_uv_a_oplga_6_vishay_veml6070"
PACKAGE = "veml6070"
BOUNDS = [2.35, 1.8, 1.]
PAGE = 9
MATERIALS = {
    "substrate": ("plastic", [.019, .079, .053], .31),
    "termination": ("metal", [.84, .51, .14], .27),
    "detector": ("metal", [.61, .57, .41], .36),
    "rim": ("plastic", [.08, .15, .125], .17),
}


def solids():
    import cadquery as cq

    def plane(z):
        return cq.Workplane("XY", origin=(0, 0, z))

    yield "substrate", plane(.05).rect(2.35, 1.8).extrude(.29).val()
    rim = plane(.34).rect(2.35, 1.8).rect(2.24, 1.69).extrude(.66)
    yield "rim", rim.edges(">Z").fillet(.018).val()
    yield "detector", plane(.34).rect(1.08, .94).extrude(.29).val()
    index = plane(.34).polyline([(-1.02, .72), (-.81, .72), (-1.02, .51)]).close()
    yield "termination", index.extrude(.016).val()
    for sign in (-1, 1):
        for n in (-1, 0, 1):
            land = plane(0).center(sign*.95, n*.6).rect(.45, .40).extrude(.05)
            yield "termination", land.val()
            bond = plane(.34).center(sign*.91, n*.19).ellipse(.09, .055).extrude(.018)
            yield "termination", bond.val()
            target = n*.351 if sign < 0 else (.412, .155, .412)[n+1] * (-1 if n < 0 else 1)
            point = plane(.63).center(sign*.48, target).rect(.09, .09).extrude(.012)
            yield "termination", point.val()
            a = cq.Vector(sign*.91, n*.19, .358)
            b = cq.Vector(sign*.48, target, .642)
            mid = cq.Vector(sign*.66, (target+n*.19)/2, .74)
            path = cq.Edge.makeThreePointArc(a, mid, b)
            wire = cq.Workplane(cq.Plane(a, normal=path.tangentAt(0))).circle(.009).sweep(cq.Wire.assembleEdges([path]))
            yield "termination", wire.val()
