"""Vishay 34295, pp. 1-2. Illustrative shield texture and winding exits."""
PART = "electronic_inductor_4_mm_x_4_mm_2_2_micro_henry_vishay_dale_ifsc1515aher2r2m01"
PACKAGE = "ifsc_1515ah_01"
PAGE = 2
BOUNDS = [4., 4., 1.8]
MATERIALS = {"core": ("plastic", [.021, .024, .028], .49),
             "shield": ("plastic", [.013, .014, .016], .59),
             "termination": ("metal", [.57, .55, .51], .42)}


def solids():
    import cadquery as cq

    def slab(z, w, d, h):
        return cq.Workplane("XY", origin=(0, 0, z)).box(w, d, h, centered=(True, True, False))

    base = slab(.08, 4, 4, .32).edges("|Z").fillet(.12)
    for x in (-1.45, 1.45):
        for y in (-2.17, 2.17):
            base = base.cut(cq.Workplane("XY", origin=(x, y, 0)).circle(.35).extrude(.5))
        pad = slab(0, 1.1, 3., .08).edges("|Z").fillet(.06)
        yield "termination", pad.translate((x, 0, 0)).val()
    yield "core", base.edges(">Z").fillet(.025).val()
    centre = slab(.4, 3.83, 3.83, 1.04).edges("|Z").fillet(.74)
    yield "shield", centre.edges("#Z").fillet(.12).val()
    top = slab(1.44, 4, 4, .36).edges("|Z").chamfer(.80)
    yield "core", top.edges().fillet(.055).val()
