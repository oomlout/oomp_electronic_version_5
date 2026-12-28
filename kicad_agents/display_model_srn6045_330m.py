"""Bourns SRN6045 p. 1. Ferrite flanges, recessed terminals, resin waist."""
PART = "electronic_inductor_6_mm_x_6_mm_33_micro_henry_bourns_srn6045_330m"
PACKAGE = "srn6045_330m"
PAGE = 1
BOUNDS = [6., 6., 4.5]
MARKING = dict(policy="illustrative_literal", text="330", physical_aspect=True,
               rotation_degrees=90, maximum_width_mm=2.51, maximum_height_mm=1.19)
INK = ("plastic", [.005, .005, .006], .56)
MATERIALS = {"coating": ("plastic", [.083, .081, .084], .54),
             "shield": ("plastic", [.019, .018, .021], .49),
             "termination": ("metal", [.56, .54, .52], .37)}


def solids():
    import cadquery as cq

    def flange(z, h):
        face = cq.Workplane("XY", origin=(0, 0, z))
        f = face.circle(3.36).extrude(h).intersect(face.box(6, 6, h, centered=(True, True, False)))
        for side in (-1, 1):
            f = f.cut(face.center(3.25*side, 0).circle(.58).extrude(h))
        return f

    yield "coating", flange(3.65, .85).edges("#Z").fillet(.05).val()
    yield "coating", flange(.12, 1.19).edges("#Z").fillet(.04).val()
    for side in (-1, 1):
        land = cq.Workplane("XY").center(side*2.125, 0).box(1.75, 2.8, .12, centered=(True, True, False))
        yield "termination", flange(0, .12).intersect(land).val()
    yield "shield", cq.Workplane("XY", origin=(0, 0, 1.31)).circle(2.87).extrude(2.34).edges().fillet(.16).val()
