"""Bourns SRP5030T-2R2M p. 1. Omit date line."""
PART = "electronic_inductor_5_7_mm_x_5_2_mm_2_2_micro_henry_bourns_srp5030t_2r2m"
PACKAGE = "srp5030t"
PAGE = 1
BOUNDS = [5.7, 5.2, 2.8]
MARKING = dict(policy="verified_literal", text="2R2", offset_y_mm=.61,
               maximum_width_mm=2.82, maximum_height_mm=1.14)
INK = ("plastic", [.032, .023, .028], .52)
MATERIALS = {"coating": ("plastic", [.29, .285, .30], .62),
             "termination": ("metal", [.76, .75, .74], .29)}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    core = block(0, 0, 1.48, 5.32, 5.2, 2.64).edges("|Z").fillet(.32)
    core = core.edges("not |Z").fillet(.11)
    for side in (-1, 1):
        shoe = block(side*2.30, 0, .08, 1.10, 1.50, .16)
        tab = block(side*2.76, 0, .66, .18, 1.50, 1.32)
        return_leg = block(side*2.65, 0, .675, .4, .34, .23)
        core = core.cut(return_leg)
        end = shoe.union(tab).edges("|Y").fillet(.052).union(return_leg)
        yield "termination", end.val()
    yield "coating", core.val()
