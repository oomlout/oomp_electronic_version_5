"""Sunlord WPN252012H, Fig. 1. Relief, finish and dot diameter illustrative."""
PART = "electronic_inductor_2_5_mm_x_2_mm_2_2_micro_henry_sunlord_wpn252012h2r2mty01"
PACKAGE = "sunlord_wpn252012h"
PAGE = 1
BOUNDS = [2.5, 2., 1.2]
MATERIALS = {"coating": ("plastic", [.063, .047, .055], .57),
             "core": ("plastic", [.032, .026, .031], .66),
             "dot": ("plastic", [.39, .36, .34], .54),
             "termination": ("metal", [.62, .61, .58], .38)}


def solids():
    import cadquery as cq

    outline = [(-1.25, -.825), (-.91, -.825), (-.79, -1.), (.79, -1.),
               (.91, -.825), (1.25, -.825), (1.25, .825), (.91, .825),
               (.79, 1.), (-.79, 1.), (-.91, .825), (-1.25, .825)]
    for z, h in ((.04, .27), (.89, .30)):
        plate = (cq.Workplane("XY", origin=(0, 0, z)).polyline(outline).close()
                 .extrude(h).edges("|Z").fillet(.075).edges(">Z").fillet(.035))
        yield "coating", plate.val()
    yield "core", (cq.Workplane("XY").box(2.33, 1.92, .58).translate((0, 0, .60))
                   .edges("|Z").fillet(.34)).val()
    for sign in (-1, 1):
        yield "termination", (cq.Workplane("XY").box(.8, 1.65, .04)
                              .edges("|Z").fillet(.06).translate((sign*.85, 0, .02))).val()
    yield "dot", cq.Workplane("XY", origin=(-.87, -.5, 1.19)).circle(.15).extrude(.01).val()
