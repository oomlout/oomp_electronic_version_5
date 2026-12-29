"""Same Sky SJ2-3593D-SMT-TR, p. 2. Entrance faces -X, ring on +Y."""
PART = "electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_same_sky_sj2_3593d_smt_tr"
PACKAGE = "sj2_3593d_smt_tr"
BOUNDS = [18.8, 8.1, 6.0]
PAGE = 2
STUDIO_TURN = True  # Entry at negative X.
MATERIALS = {
    "ceramic": ("plastic", [.011, .012, .014], .28),
    "termination": ("metal", [.74, .74, .71], .22),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x - 6.9, y, z)).box(w, d, h, centered=(True, True, False))

    def axial(x, r, length):
        return cq.Workplane("YZ", origin=(x - 6.9, 0, 2.5)).circle(r).extrude(length)

    body = box(7.25, 0, .05, 14.5, 6., 4.95).edges("|Z").fillet(.09)
    body = body.union(box(.44, 0, .05, .88, 6.20, 4.95))
    body = body.union(axial(-2.5, 2.5, 2.52).edges("<X").fillet(.18))
    body = body.cut(axial(-2.6, 1.8, 14.35)).cut(axial(-2.6, 2.05, .27))
    for x, y, w in ((1.5, 1, .86), (4.3, 1, .97), (2.4, -1, 1.), (11.8, -1, 1.50)):
        body = body.cut(box(x, 2.70*y, .54, w+.35, 1.45, 4.55))
        yield "termination", box(x, y*3.04, 0, w, 2.02, .20).val()
        yield "termination", box(x, y*2.36, .08, w, .20, 4.60).val()
        yield "termination", box(x, y*1.99, 4.52, w, .92, .18).val()
        yield "termination", box(x, y*1.98, 2.14, w, .64, .65).edges("|X").fillet(.13).val()
    yield "ceramic", body.val()
    yield "termination", box(15.3, .80, 0, 2., 1.48, .20).val()
    yield "termination", box(14.63, .80, .13, .26, 1.48, 1.9).val()
    for x in (3.5, 10.5):
        peg = cq.Workplane("XY", origin=(x-6.9, 0, -1.)).circle(.75).extrude(1.12)
        yield "ceramic", peg.edges("<Z").chamfer(.18).val()
