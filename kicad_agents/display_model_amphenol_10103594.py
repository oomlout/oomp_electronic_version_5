"""FCI 10103594 Rev A. Mating face towards -Y. Board seating plane Z=0."""
PART = "electronic_connector_micro_usb_surface_mount_5_pin_right_angle_amphenol_fci_10103594_0001lf"
PACKAGE = "amphenol_10103594"
BOUNDS = [8.04, 5.94, 2.99]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.012, .012, .014], .23),
    "pin_indicator": ("metal", [.98, .68, .26], .19),
    "termination": ("metal", [.60, .61, .62], .22),
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    def profile(points, r):
        return (cq.Workplane("XZ", origin=(0, 2.50, 0)).polyline(points).close()
                .extrude(5).edges("|Y").fillet(r))

    # Rolled shield. End chamfers below the tongue key the Micro-B opening.
    outside = [(-3.75, 2.45), (3.75, 2.45), (3.75, 1.02), (2.86, 0),
               (-2.86, 0), (-3.75, 1.02)]
    inside = [(-3.45, 2.15), (3.45, 2.15), (3.45, 1.14), (2.73, .30),
              (-2.73, .30), (-3.45, 1.14)]
    shell = profile(outside, .25).cut(profile(inside, .12))
    shell = shell.cut(block(0, 0, .14, .045, 5.1, .48))
    for side in (-1, 1):
        for y, d in ((-1.06, 1.24), (1.65, .84)):
            x = side * 2.35
            shell = shell.cut(block(x, y, 2.30, .98, d, .64))
            spring = block(x, y, 2.26, .74, d, .13).rotate(
                (0, y, 2.26), (1, y, 2.26), 8)
            yield "termination", spring.val()
        # The 8.04 mm reference width includes the flared entry lips.
        lip = [(side * x, y) for x, y in ((3.45, -2.49), (3.75, -2.49),
               (4.02, -3.04), (3.78, -3.12))]
        yield "termination", cq.Workplane("XY", origin=(0, 0, 1.05)).polyline(lip).close().extrude(1.27).val()
        for x, y, d in ((2.425, 2.10, .68), (2.725, -.93, .8)):
            yield "termination", block(x * side, y, -.14, .23, d, .80).edges("<Z").chamfer(.06).val()
    yield "termination", shell.val()
    yield "ceramic", block(0, 1.77, 1.215, 5.32, 1.46, 1.83).edges("|Z").fillet(.06).val()
    yield "ceramic", block(0, -.75, 1.47, 3.82, 3.64, .52).edges("|Y").fillet(.08).val()
    for pos in range(-2, 3):
        x = pos * .65
        yield "pin_indicator", block(x, -.73, 1.18, .25, 3.38, .07).edges("|Y").fillet(.025).val()
        yield "termination", block(x, 2.46, .075, .25, .72, .15).val()
