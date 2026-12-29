"""Keystone 3003 rev N. Empty retainer, insertion from +Y, bent legs down."""
PART = "electronic_battery_holder_cr2032_through_hole_2_leg_keystone_electronics_3003"
PACKAGE = "keystone_3003"
BOUNDS = [22.61, 19.86, 6.73]
PAGE = 1
MATERIALS = {"termination": ("metal", [.67, .66, .65], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # The nominal centre of the hole row is 10.58 from the stop.
    top = (cq.Workplane("XY", origin=(0, 0, 6.48)).moveTo(-3.785, -10.58)
           .lineTo(3.785, -10.58).lineTo(10.555, -4.71).lineTo(10.555, 5.98)
           .threePointArc((7.255, 9.28), (5.15, 8.52))
           .threePointArc((0, 6.52), (-5.15, 8.52))
           .threePointArc((-7.255, 9.28), (-10.555, 5.98))
           .lineTo(-10.555, -4.71).close().extrude(.25))
    plus = box(0, -7.55, 6.4, .48, 3.18, .5).union(box(0, -7.55, 6.4, 3.18, .48, .5))
    top = top.cut(plus.edges("|Z").fillet(.18))
    for x in (-5.535, 5.535):
        top = top.cut(cq.Workplane("XY", origin=(x, -1.57, 6.4)).circle(3.07).extrude(.5))
        top = top.cut(box(x, 1.92, 6.4, 3.22, 6.96, .5))
    top = top.union(box(0, -10.455, 3.43, 7.57, .25, 3.1))
    yield "termination", top.val()

    for s in (-1, 1):
        x = s * 5.535
        leaf = (cq.Workplane("XY", origin=(x, 0, 4.01)).moveTo(-1.59, .12)
                .lineTo(-1.59, -1.94).threePointArc((0, -3.53), (1.59, -1.94))
                .lineTo(1.59, .12).close().extrude(.25))
        ramp = (cq.Workplane("YZ", origin=(x - 1.59, 0, 0))
                .polyline([(0, 4.01), (5.4, 6.48), (5.4, 6.73), (0, 4.26)])
                .close().extrude(3.18))
        yield "termination", leaf.union(ramp).val()

        wall = box(s * 10.43, 0, 2.77, .25, 9.42, 3.78)
        profile = [(10.305, 2.85), (10.305, 2.04), (10.98, 1.29), (9.94, .18),
                   (10.13, 0), (11.305, 1.29), (10.555, 2.14), (10.555, 2.85)]
        foot = (cq.Workplane("XZ", origin=(0, .785, 0))
                .polyline([(s * u, z) for u, z in profile]).close().extrude(1.57))
        yield "termination", wall.union(foot).val()
