"""Taiyo Yuden BRL3225T150K. Covered winding, illustrative ferrite ends."""
PART = "electronic_inductor_1210_15_micro_henry_taiyo_yuden_brl3225t150k"
PACKAGE = "brl3225t150k"
BOUNDS = [3.2, 2.5, 1.7]
PAGE = 1
MATERIALS = {
    "coating": ("plastic", [.045, .035, .040], .48),
    "ferrite": ("plastic", [.039, .040, .052], .39),
    "termination": ("metal", [.72, .72, .72], .32),
}


def solids():
    import cadquery as cq

    def block(x, z, l, w, h, r):
        return (cq.Workplane("XY", origin=(x, 0, z))
                .box(l, w, h, centered=(True, True, False))
                .edges().fillet(r).val())

    yield "coating", block(0, .13, 2.00, 2.46, 1.55, .08)
    for side in (-1, 1):
        yield "ferrite", block(1.30 * side, .115, .60, 2.50, 1.585, .08)
        yield "termination", block(1.225 * side, 0, .75, 2.47, .115, .052)
