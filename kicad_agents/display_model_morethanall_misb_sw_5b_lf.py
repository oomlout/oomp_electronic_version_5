"""MISB-SW-5B-LF. The flared mouth faces -Y. Display illustration in mm."""
PART = "electronic_connector_micro_usb_surface_mount_5_pin_right_angle_morethanall_misb_sw_5b_lf"
PACKAGE = "morethanall_misb_sw_5b_lf"
BOUNDS = [8.80, 5.90, 2.90]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.016, .016, .019], .25),
    "pin_indicator": ("metal", [.76, .54, .30], .22),
    "termination": ("metal", [.60, .61, .62], .22),
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    def profile(points, r):
        return (cq.Workplane("XZ", origin=(0, 2.50, 0)).polyline(points).close()
                .extrude(5).edges("|Y").fillet(r))

    outside = [(-3.70, 2.35), (3.70, 2.35), (3.70, .88), (2.85, 0),
               (-2.85, 0), (-3.70, .88)]
    inside = [(-3.45, 2.10), (3.45, 2.10), (3.45, .98), (2.75, .25),
              (-2.75, .25), (-3.45, .98)]
    shell = profile(outside, .22).cut(profile(inside, .12))
    shell = shell.cut(block(0, 0, .12, .045, 5.1, .48))
    for side in (-1, 1):
        x = side * 2.40
        shell = shell.cut(block(x, -.72, 2.23, .70, 1.96, .60))
        spring = block(x, -.48, 2.16, .54, 1.55, .14).rotate(
            (0, -.48, 2.16), (1, -.48, 2.16), 6)
        yield "termination", spring.val()
        lip = [(side * x, y) for x, y in ((3.45, -2.49), (3.70, -2.49),
               (4.0, -3.02), (3.78, -3.10))]
        yield "termination", cq.Workplane("XY", origin=(0, 0, .98)).polyline(lip).close().extrude(1.24).val()
        # Folded SMT ears. Two additional solder areas are integral to the base.
        yield "termination", block(side * 3.65, -.35, .54, .16, .90, 1.08).val()
        yield "termination", block(side * 3.95, -.35, .08, .90, .90, .16).edges("|Z").fillet(.08).val()
    for z, sign in [(2.35, 1), (0, -1)]:
        lip = [(-2.49, z), (-3.06, z + sign * .275), (-3.10, z + sign * .108),
               (-2.49, z - sign * .19)]
        yield "termination", cq.Workplane("YZ", origin=(-2.62, 0, 0)).polyline(lip).close().extrude(5.24).val()
    yield "termination", shell.val()
    yield "ceramic", block(0, 1.77, 1.18, 5.32, 1.46, 1.82).edges("|Z").fillet(.06).val()
    yield "ceramic", block(0, -.75, 1.47, 3.82, 3.64, .52).edges("|Y").fillet(.08).val()
    for pos in range(-2, 3):
        x = pos * .65
        yield "pin_indicator", block(x, -.73, 1.18, .25, 3.38, .07).edges("|Y").fillet(.025).val()
        yield "termination", block(x, 2.44, .075, .25, .72, .15).val()
