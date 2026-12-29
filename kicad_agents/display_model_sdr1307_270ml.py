"""SDR1307-270ML, Bourns rev 03/18 p. 1 and C3221074 product photos."""
PART = "electronic_inductor_13_mm_x_13_mm_27_micro_henry_bourns_sdr1307_270ml"
PACKAGE = "sdr1307_270ml"
BOUNDS = [13., 13., 7.]
PAGE = 1
MARKING = dict(policy="verified_literal", text="270", physical_aspect=True,
               maximum_width_mm=5.1, maximum_height_mm=2.47, offset_x_mm=.42)
INK = ("plastic", [.018, .012, .008], .54)
MATERIALS = {
    "coating": ("plastic", [.116, .124, .136], .49),
    "wire": ("metal", [.41, .13, .043], .36),
    "termination": ("metal", [.75, .74, .71], .29),
    "dot": INK,
}


def solids():
    import cadquery as cq

    def disc(radius, z, height):
        return cq.Workplane("XY", origin=(0, 0, z)).circle(radius).extrude(height)

    top = disc(6.5, 5.55, 1.45).edges(">Z").chamfer(.34)
    for x in (-6.43, 6.43):
        top = top.cut(cq.Workplane("XY", origin=(x, 0, 5.4)).circle(.86).extrude(1.8))
    dot = cq.Workplane("XY", origin=(-3., 0, 6.975)).circle(.43).extrude(.025)
    yield "dot", dot.val()
    yield "coating", top.cut(dot).val()
    yield "coating", disc(4.37, 1.91, 3.64).val()
    yield "wire", disc(5.035, 1.91, 3.64).cut(disc(4.37, 1.90, 3.66)).val()
    for i in range(9):
        yield "wire", cq.Solid.makeTorus(5.22, .198, (0, 0, 2.12+i*.402))

    lower = disc(6.5, .16, 1.75).edges("<Z").chamfer(.34)
    slot = cq.Workplane("XY", origin=(0, 0, .28)).box(14., 5., 1.3)
    yield "coating", lower.cut(slot).val()
    for sign in (-1, 1):
        clip = cq.Workplane("XY", origin=(0, sign*4.5, .08)).box(14., 4., .4)
        yield "termination", disc(6.16, 0, .16).intersect(clip).val()
