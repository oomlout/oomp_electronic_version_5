"""4UCON B2, 439NH24801, rightmost circuit without shunts."""
PART = "electronic_connector_audio_jack_3_5_mm_trrs_right_angle_surface_mount_4ucon_18510"
PACKAGE = "4ucon_18510"
PAGE = 1
BOUNDS = [14, 9.1, 5]
STUDIO_TURN = True
MATERIALS = {"coating": ("plastic", [.018, .019, .021], .34),
             "termination": ("metal", [.92, .67, .27], .29)}


def solids():
    import cadquery as cq

    def block(x, y, z, a, b, c):
        return cq.Workplane("XY").box(a, b, c).translate((x, y, z))

    def axial(x, radius, length):
        return cq.Workplane("YZ", origin=(x, 0, 2)).circle(radius).extrude(length)

    # Housing datum at the board edge. The collar overhangs the PCB.
    body = block(6, 0, 2.05, 12, 6.2, 4.10).edges().fillet(.08)
    neck = axial(-1, 2.28, 1.02)
    lip = axial(-2, 2.50, 1.05).edges("<X").fillet(.08)
    body = body.union(neck).union(lip).cut(axial(-2.1, 1.8, 13.60))
    for x, direction in ((2.8, -1), (9.3, 1), (5.5, -1), (2.8, 1)):
        body = body.cut(block(x, direction*3.08, 1.08, 1.20, .48, 2.32))
        yield "termination", block(x, direction*3.73, .09, 1, 1.64, .18).edges("|Z").fillet(.10).val()
        yield "termination", block(x, direction*2.96, .89, 1, .18, 1.64).val()
    yield "coating", body.val()
    post = cq.Workplane("XY", origin=(10.5, 0, -.5)).circle(.60).extrude(.5)
    yield "coating", post.edges("<Z").chamfer(.08).val()
