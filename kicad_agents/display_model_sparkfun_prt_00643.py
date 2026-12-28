"""PRT-00643, 4UCON 04908 A2. Socket faces -Y, latch down. Display only."""
PART = "electronic_connector_rj45_8p8c_through_hole_right_angle_sparkfun_prt_00643"
PACKAGE = "sparkfun_prt_00643"
BOUNDS = [15.24, 20.57, 19.80]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.011, .012, .014], .35),
    "termination": ("metal", [.68, .53, .28], .34),
    "pin_indicator": ("metal", [.81, .52, .16], .20),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Peg centreline Y=0, top of PCB Z=0. Front elevation and sloped back.
    side = [(-10.41, .80), (-10.41, 15.80), (7.62, 15.80),
            (10.16, 4.15), (10.16, 0), (0, 0), (0, .80)]
    shell = cq.Workplane("YZ", origin=(-7.62, 0, 0)).polyline(side).close().extrude(15.24)
    shell = shell.edges(cq.selectors.NearestToPointSelector((0, 7.62, 15.80))).fillet(1.75)
    # Opening widths and internal profiles are estimated from the keyed front view.
    aperture = [(-5.955, 12.90), (-5.955, 9), (-6.27, 9), (-6.27, 6.5),
                (-5.955, 6.5), (-5.955, 6.07), (-4.35, 6.07), (-4.35, 4.38),
                (-2.03, 4.38), (-2.03, 1.73), (2.03, 1.73), (2.03, 4.38),
                (4.35, 4.38), (4.35, 6.07), (5.955, 6.07), (5.955, 6.5),
                (6.27, 6.5), (6.27, 9), (5.955, 9), (5.955, 12.90)]
    pocket = cq.Workplane("XZ", origin=(0, 3.9, 0)).polyline(aperture).close().extrude(14.5)
    shell = shell.cut(pocket).cut(box(0, -3.64, 12.84, 8.7, 13.82, 2.47))
    shell = shell.cut(box(0, 1.9, 15.17, 8.7, 16.4, 1.0))
    for i in range(8):
        x = (i - 3.5) * 1.016
        shell = shell.cut(box(x, -4, 15, .59, 12.9, .28))
        contact = cq.Solid.makeCylinder(.175, 10.95, (x, -8.35, 14.95), (0, 10.2, -3.97))
        yield "pin_indicator", contact
        lead = cq.Workplane("XY").center((i-3.5)*1.27, 8.89 if i%2 else 6.35)
        yield "termination", lead.circle(.175).extrude(-4.0).edges("<Z").fillet(.06).val()
    yield "ceramic", shell.val()
    for s in (-1, 1):
        post = cq.Workplane("XY").center(s*5.715, 0)
        peg = post.circle(1.55).extrude(-2.10).union(post.circle(1.30).extrude(-3.60))
        barb = cq.Solid.makeCone(1.30, 1.65, 1.10, (s*5.715, 0, -3.60))
        peg = peg.union(barb).cut(box(s*5.715, 0, -3.63, .60, 4., 2.94))
        yield "ceramic", peg.val()
