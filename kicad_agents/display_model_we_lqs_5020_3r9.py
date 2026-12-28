"""Würth Elektronik WE-LQS 5020, 74404052039 Rev 002.001 p. 1."""
PART = "electronic_inductor_5_mm_x_5_mm_3_9_micro_henry_wurth_elektronik_74404052039"
PACKAGE = "we_lqs_5020"
PAGE = 1
BOUNDS = [5., 5., 2.]
MARKING = dict(policy="verified_literal", text="3R9", physical_aspect=True,
               maximum_width_mm=2.60, maximum_height_mm=.87)
INK = ("plastic", [.48, .46, .42], .5)
MATERIALS = {"coating": ("plastic", [.034, .035, .037], .51),
             "shield": ("plastic", [.016, .015, .016], .42),
             "pin_indicator": INK,
             "termination": ("metal", [.60, .59, .57], .34)}


def solids():
    import cadquery as cq

    def slab(z, w, d, h):
        return cq.Workplane("XY", origin=(0, 0, z)).box(w, d, h, centered=(True, True, False))

    base = slab(.09, 5, 5, .51).edges("|Z").chamfer(1.19)
    yield "shield", base.edges().fillet(.045).val()
    waist = cq.Workplane("XY", origin=(0, 0, .60)).circle(2.24).extrude(.90)
    yield "shield", waist.edges().fillet(.23).val()
    cap = slab(1.5, 4.6, 5, .496).edges("|Z").chamfer(1.02)
    yield "coating", cap.edges().fillet(.045).val()
    yield "pin_indicator", slab(1.996, .48, .48, .004).translate((1.49, -1.40, 0)).val()
    for x in (-1.875, 1.875):
        electrode = slab(0, 1.25, 4, .09).edges("|Z").fillet(.04)
        yield "termination", electrode.translate((x, 0, 0)).val()
        for side in (-1, 1):
            lip = slab(.09, .67, .10, .30).edges("|X").fillet(.028)
            yield "termination", lip.translate((x, side*1.95, 0)).val()
