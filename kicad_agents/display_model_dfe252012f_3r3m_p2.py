"""Murata DFE252012F-3R3M=P2 outline for catalogue display. Millimetres, mounting face down."""
PART = "electronic_inductor_1008_3_3_micro_henry_murata_dfe252012f_3r3m_p2"
PACKAGE = "dfe252012f_3r3m_p2"
BOUNDS = [2.5,2,1.2]
PAGE = 1
MATERIALS = {
    "coating": ("plastic", [.060, .056, .060], .58),
    "termination": ("metal", [.74, .72, .68], .30),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "coating", box(0, 0, .025, 1.30, 1.96, 1.15).edges("|X").fillet(.06).val()
    for side in (-1, 1):
        end = box(side*.95, 0, 0, .6, 2., 1.2).edges("|X").fillet(.08)
        yield "termination", end.edges(">X" if side > 0 else "<X").fillet(.035).val()
