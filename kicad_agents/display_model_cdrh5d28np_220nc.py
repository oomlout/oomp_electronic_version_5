"""Sumida CDRH5D28NP-220NC display model. Mechanical reference p. 1."""
PART = "electronic_inductor_cdrh5d28_surface_mount_22_micro_henry_sumida_cdrh5d28np_220nc"
PACKAGE = "cdrh5d28np_220nc"
BOUNDS = [5.7, 5.7, 3.0]
PAGE = 2
MATERIALS = {"coating": ("plastic", [.029, .028, .031], .48),
             "core": ("plastic", [.017, .016, .018], .47),
             "termination": ("metal", [.66, .63, .61], .29)}
MARKING = dict(policy="verified_literal", text="220", physical_aspect=True,
               maximum_width_mm=3.14, maximum_height_mm=1.37)
INK = ("plastic", [.57, .54, .51], .44)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))


    span = BOUNDS[0]
    small = span < 5.
    cut = 1.713 if small else .48
    core = box(0, 0, .13, span, span, 2.58).edges("|Z").chamfer(cut)
    yield "core", core.edges("not |Z").fillet(.08).val()
    cap = cq.Workplane("XY", origin=(0, 0, 2.71)).circle(1.74 if small else 2.67).extrude(.29)
    yield "coating", cap.edges(">Z").fillet(.115).val()
    for s in (-1, 1):
        w, d = (.83, .91) if small else (1.54, 4.49)
        foot = box(s*(span-w)/2, 0, 0, w, d, .135)
        fold = box(s*(span-.11)/2, 0, .128, .11, d, .51)
        yield "termination", foot.union(fold).edges("|Y").fillet(.043).val()
