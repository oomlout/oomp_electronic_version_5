"""PRT-00132, 4UCON 14869. Socket faces -Y, latch down. Display only."""
PART = "electronic_connector_rj12_6p6c_through_hole_right_angle_sparkfun_prt_00132"
PACKAGE = "sparkfun_prt_00132"
BOUNDS = [13.54, 20.57, 20.04]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.011, .012, .014], .35),
    "termination": ("metal", [.65, .66, .65], .34),
    "pin_indicator": ("metal", [.81, .52, .16], .20),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Peg centreline Y=0, top of PCB Z=0. Front elevation and sloped back.
    side = [(-10.41, .70), (-10.41, 15.70), (7.62, 15.70),
            (10.16, 4.15), (10.16, 0), (0, 0), (0, .70)]
    shell = cq.Workplane("YZ", origin=(-6.67, 0, 0)).polyline(side).close().extrude(13.34)
    shell = shell.edges(cq.selectors.NearestToPointSelector((0, 7.62, 15.70))).fillet(1.75)
    # Opening widths and internal profiles are estimated from the keyed front view.
    aperture = [(-4.95, 12.6), (-4.95, 9), (-5.55, 9), (-5.55, 6.5),
                (-4.95, 6.5), (-4.95, 5.4), (-3.45, 5.4), (-3.45, 4.1),
                (-2.15, 4.1), (-2.15, 1.32), (2.15, 1.32), (2.15, 4.1),
                (3.45, 4.1), (3.45, 5.4), (4.95, 5.4), (4.95, 6.5),
                (5.55, 6.5), (5.55, 9), (4.95, 9), (4.95, 12.6)]
    pocket = cq.Workplane("XZ", origin=(0, 3.9, 0)).polyline(aperture).close().extrude(14.5)
    shell = shell.cut(pocket).cut(box(0, -3.64, 12.55, 6.95, 13.82, 2.47))
    shell = shell.cut(box(0, 1.9, 15.17, 5.1, 16.4, 1.0))
    for i in range(6):
        x = (i - 2.5) * 1.02
        shell = shell.cut(box(x, -4, 15, .59, 12.9, .28))
        contact = cq.Solid.makeCylinder(.175, 10.95, (x, -8.35, 14.95), (0, 10.2, -3.97))
        yield "pin_indicator", contact
        lead = cq.Workplane("XY").center((i-2.5)*1.27, 6.35 if i%2 else 8.89)
        yield "termination", lead.circle(.175).extrude(-4.30).edges("<Z").fillet(.06).val()
    yield "ceramic", shell.val()
    for s in (-1, 1):
        post = cq.Workplane("XY").center(s*5.08, 0)
        peg = post.circle(1.48).extrude(-2.10).union(post.circle(1.30).extrude(-4.34))
        barb = cq.Solid.makeCone(1.30, 1.69, 1.60, (s*5.08, 0, -4.34))
        peg = peg.union(barb).cut(box(s*5.08, 0, -4.37, .60, 4., 3.15))
        yield "ceramic", peg.val()
