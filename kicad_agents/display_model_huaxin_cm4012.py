"""Huaxin 2520, page 5 marking option with load code."""
PART = "electronic_crystal_2520_surface_mount_4_pin_12_mhz_10_pf_100_ohm_esr_huaxin_cm4012m00010001"
PACKAGE = "huaxin_cm4012"
BOUNDS = [2.55, 2.05, .60]
PAGE = 5
MARKING = dict(policy="verified_literal", text="12.000\nH.C10", physical_aspect=True,
               maximum_width_mm=1.20, maximum_height_mm=.71)
INK = ("plastic", [.035, .031, .029], .44)
MATERIALS = {"coating": ("metal", [.56, .54, .50], .34),
             "ceramic": ("plastic", [.054, .046, .048], .34),
             "termination": ("metal", [.91, .57, .18], .25)}


def solids():
    import cadquery as cq

    def slab(z, x, y, h, r):
        return cq.Workplane("XY", origin=(0, 0, z)).box(x, y, h).edges("|Z").fillet(r)

    yield "ceramic", slab(.24, 2.55, 2.05, .42, .075).val()
    yield "coating", slab(.49, 2.49, 1.99, .08, .16).val()
    yield "coating", slab(.565, 2.30, 1.80, .07, .14).edges(">Z").fillet(.03).val()
    for x in (-1, 1):
        for y in (-1, 1):
            cut = .18 if x == y == -1 else .045
            pad = [(x*a, y*b) for a, b in [(.35+cut, .30), (1.25, .30), (1.25, 1.),
                                           (.35, 1.), (.35, .30+cut)]]
            yield "termination", cq.Workplane("XY").polyline(pad).close().extrude(.03).val()
