"""Murata LQM2MPN2R2NG0L, JELF243B_0022R-01 section 5. No marking per section 6."""
PART = "electronic_inductor_2_mm_x_1_6_mm_2_2_micro_henry_murata_lqm2mpn2r2ng0l"
PACKAGE = "lqm2mpn_201609"
PAGE = 2
BOUNDS = [2., 1.6, .9]
MATERIALS = {
    "ceramic": ("plastic", [.041, .038, .039], .54),
    "termination": ("metal", [.59, .59, .58], .35),
}


def solids():
    import cadquery as cq

    core = cq.Workplane("XY", origin=(0, 0, .45)).box(1.09, 1.554, .854)
    yield "ceramic", core.edges("|X").fillet(.048).val()
    for x in (-.75, .75):
        cap = cq.Workplane("XY", origin=(x, 0, .45)).box(.50, 1.6, .9)
        yield "termination", cap.edges("|X").fillet(.058).edges("not |X").fillet(.022).val()
