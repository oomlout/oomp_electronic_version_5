"""LQH5BPN150M38L display model. Murata JELF243A_0122K-01 page 2."""
PART = "electronic_inductor_4_9_mm_x_4_9_mm_15_micro_henry_murata_lqh5bpn150m38l"
PACKAGE = "lqh5bpn150m38l"
PAGE = 2
BOUNDS = [4.9, 4.9, 4.]
MATERIALS = {
    "core": ("plastic", [.135, .132, .15], .51),
    "coating": ("plastic", [.067, .024, .018], .34),
    "termination": ("metal", [.79, .75, .68], .29),
    "winding": ("metal", [.71, .31, .125], .36),
}


def solids():
    import cadquery as cq

    outline = [(-2.45, -2.), (-1.63, -2.), (-1.31, -2.45), (1.31, -2.45),
               (1.63, -2.), (2.45, -2.), (2.45, 2.), (1.63, 2.), (1.31, 2.45),
               (-1.31, 2.45), (-1.63, 2.), (-2.45, 2.)]
    for z in (.09, 3.34):
        flange = cq.Workplane("XY", origin=(0, 0, z)).polyline(outline).close().extrude(.66)
        yield "core", flange.edges("|Z").fillet(.14).edges("not |Z").fillet(.055).val()
    waist = (cq.Workplane("XZ").moveTo(0, .74).lineTo(2.35, .74)
             .threePointArc((2.09, 2.04), (2.35, 3.35)).lineTo(0, 3.35).close().revolve())
    yield "coating", waist.val()
    for side in (-1, 1):
        pad = cq.Workplane("XY", origin=(side*1.70, 0, .05)).box(1.5, 3.96, .1)
        yield "termination", pad.edges("|Z").fillet(.14).val()
        end = cq.Workplane("XY", origin=(1.97*side, -2.*side, .06)).circle(.095).extrude(.65)
        yield "winding", end.val()
