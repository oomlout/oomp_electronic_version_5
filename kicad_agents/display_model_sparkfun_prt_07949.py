"""SparkFun PRT-07949. Single clip shown using Keystone 92 reference geometry."""
PART = "electronic_battery_holder_aa_through_hole_single_clip_sparkfun_prt_07949"
PACKAGE = "sparkfun_prt_07949"
PAGE = 1
BOUNDS = [9.53, 13.8, 18.87]
MATERIALS = {
    "coating": ("metal", [.58, .54, .52], .28),
    "termination": ("metal", [.54, .51, .50], .34),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = box(0, 0, 0, 9.53, 9.37, .30).edges("|Z").fillet(.46)
    for y in (-3.08, 3.08):
        base = base.cut(box(3.70, y, -.1, 3, 2.96, .6))
    yield "coating", base.val()

    # Spring plate with shallow crown, punched hole and drawn contact.
    back = (cq.Workplane("YZ", origin=(-4.75, 0, 0)).moveTo(-3.96, .2)
            .lineTo(3.96, .2).lineTo(3.96, 13.46).threePointArc((0, 15.086), (-3.96, 13.46))
            .close().extrude(.30))
    bore = cq.Workplane("YZ", origin=(-5, 2.38, 3.18)).circle(.66).extrude(1)
    back = back.cut(bore)
    cap = (cq.Workplane("XY", origin=(-4.45, 0, 9.11)).moveTo(-.12, 0)
           .lineTo(-.12, 2.375).lineTo(0, 2.375)
           .threePointArc((.93, 1.35), (1.27, .22)).lineTo(1.27, 0).close().revolve(360, (0, 0), (1, 0)))
    plate = back.union(cap).rotate((-4.6, 0, .2), (-4.6, 1, .2), 4)
    yield "coating", plate.val()

    # The two free ears spread to admit the cell.
    ear = (cq.Workplane("YZ", origin=(-1.585, 0, 0)).moveTo(4.385, .18)
           .lineTo(4.385, 3.05).threePointArc((6.60, 8.30), (5.16, 12.67))
           .lineTo(6.27, 14.62).lineTo(6.53, 14.47).lineTo(5.52, 12.68)
           .threePointArc((6.9006, 8.30), (4.685, 2.93)).lineTo(4.685, .18)
           .close().extrude(6.35).edges("|X").fillet(.06))
    for side in (ear, ear.mirror("XZ")):
        yield "coating", side.val()
    for s, x in ((1, -3.005), (-1, 4.615)):
        profile = [(x+s*a, z) for a, z in [
            (-.15, .15), (-.15, -.44), (.36, -1.78), (-.15, -3.2),
            (-.15, -3.81), (.15, -3.81), (.15, -3.25), (.68, -1.78),
            (.15, -.38), (.15, .15)]]
        leg = cq.Workplane("XZ", origin=(0, .785, 0)).polyline(profile).close().extrude(1.57)
        yield "termination", leg.edges("<Z and |X").fillet(.56).val()
