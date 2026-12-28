"""Sullins 10489 Rev F. View D with the first foot toward the near edge."""
PART = "electronic_connector_header_2_mm_pitch_surface_mount_single_row_10_pin_socket_sullins_nppn101bfld_rc"
PACKAGE = "nppn101bfld_rc"
BOUNDS = [20.50, 4., 4.60]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.017, .018, .020], .43),
    "termination": ("metal", [.89, .56, .17], .26),
}


def solids():
    import cadquery as cq

    centres = [(-9. + 2*i, 0.) for i in range(10)]
    body = cq.Workplane("XY", origin=(0, 0, .20)).box(20.50, 2.40, 4.40, centered=(True, True, False))
    body = body.edges("|Z").fillet(.055).edges(">Z").fillet(.035)
    body = body.faces(">Z").workplane().pushPoints(centres).rect(.72, .72).cutBlind(-3.89)
    mouths = body.faces(">Z").edges().filter(lambda e: abs(e.Length() - .72) < .001)
    yield "ceramic", mouths.chamfer(.20).val()
    for i, (x, _) in enumerate(centres):
        side = -1 if i % 2 == 0 else 1
        foot = (cq.Workplane("XY", origin=(x, side*1.14, 0))
                .box(.50, 1.72, .20, centered=(True, True, False))
                .edges("|Z").fillet(.085).edges(">Z").fillet(.025))
        yield "termination", foot.val()
        for sign in (-1, 1):
            spring = (cq.Workplane("YZ", origin=(x-.23, 0, 0))
                      .polyline([(sign*y, z) for y,z in
                                 [(.35,.71), (.22,2.10), (.31,2.48), (.35,2.48), (.29,2.10), (.36,.71)]])
                      .close().extrude(.46))
            yield "termination", spring.val()
