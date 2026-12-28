"""Taiyo Yuden NR5040T6R8M outline for catalogue display. Millimetres, mounting face down."""
PART = "electronic_inductor_5_mm_x_5_mm_6_8_micro_henry_taiyo_yuden_nr5040t6r8m"
PACKAGE = "nr5040t6r8m"
BOUNDS = [4.9,4.9,4.1]
PAGE = 1
MATERIALS = {
    "coating": ("plastic", [.060, .056, .060], .58),
    "termination": ("metal", [.74, .72, .68], .30),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    core = box(0, 0, .18, 4.9, 4.9, 3.92).edges("|Z").chamfer(.88)
    yield "coating", core.edges(">Z").fillet(.09).val()
    for side in (-1, 1):
        foot = box(side*1.845, 0, 0, 1.2, 3.3, .18)
        yield "termination", foot.edges("|Z").fillet(.07).val()
