"""Same Sky CBT-09427-SMT-TR. Drawing p. 2, port toward +Y, positive at -X."""
PART = "electronic_buzzer_magnetic_passive_surface_mount_9_mm_2730_hz_same_sky_cbt_09427_smt_tr"
PACKAGE = "cbt_09427_smt_tr"
BOUNDS = [10.5, 10.5, 2.90]
PAGE = 2
MATERIALS = {
    "ceramic": ("plastic", [.026, .026, .032], .50),
    "coating": ("plastic", [.005, .005, .008], .57),
    "pin_indicator": ("plastic", [.59, .57, .54], .46),
    "termination": ("metal", [.81, .62, .33], .30),
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = cq.Workplane("XY")
    body = base.circle(4.5).extrude(2.5).union(block(0, 4.4, 0, 5.2, 3.2, 2.5))
    body = body.edges("|Z").fillet(.12).edges(">Z").fillet(.065)
    body = body.cut(block(0, 5.28, 1.31, 4.1, 1.8, .85))
    for x in (-3.95, 3.95):
        tab = block(x, 0, 0, 2.6, 1.5, .15)
        body = body.cut(tab)
        yield "termination", tab.edges("|Z").fillet(.055).val()
    for x, y in [(3.94, 2.275), (-2.275, -3.94)]:
        boss = base.center(x, y).circle(.35).extrude(2.76).translate((0, 0, -.4))
        body = body.union(boss.edges("<Z").fillet(.055))
    yield "coating", block(0, 4.39, 1.31, 4.1, .02, .85).val()
    # The circled plus is fixed. The example week and year are lot-dependent.
    ring = base.center(-2.88, 0).circle(.73).circle(.63).extrude(.004).translate((0, 0, 2.5))
    cross = block(-2.88, 0, 2.5, 1.27, .16, .004).union(block(-2.88, 0, 2.5, .16, 1.27, .004))
    ink = ring.union(cross).translate((0, 0, -.004))
    yield "ceramic", body.cut(ink).val()
    yield "pin_indicator", ink.val()
